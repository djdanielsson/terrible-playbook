#!/usr/bin/env python3
"""Capture APME findings at the assessment gate for synthetic fixture projects."""
import argparse
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
from pathlib import Path
from queue import Queue
import sys

import grpc
from google.protobuf.json_format import MessageToDict

from apme.v1 import common_pb2, engine_pb2, engine_pb2_grpc


def assess(stub, target, version, collections, timeout, enable):
    """Submit fixture content and close the session before approving changes."""
    files = [
        common_pb2.File(path=path.relative_to(target).as_posix(), content=path.read_bytes())
        for path in sorted(target.rglob("*"))
        if path.is_file() and not path.is_symlink()
        and path.name != "cases.json"
        and ".git" not in path.relative_to(target).parts
    ]
    session_id = "fixtures_" + hashlib.sha256(
        "\n".join([version, *collections]).encode()
    ).hexdigest()[:16]
    commands = Queue()
    commands.put(engine_pb2.SessionCommand(upload=engine_pb2.ScanChunk(
        project_root=str(target),
        last=True,
        files=files,
        options=engine_pb2.ScanOptions(
            ansible_core_version=version,
            session_id=session_id,
            collection_specs=collections,
            skip_collection_health=True,
            skip_dep_audit=True,
            rule_configs=[engine_pb2.RuleConfig(rule_id=rule, enabled=True) for rule in enable],
        ),
        fix_options=engine_pb2.FixOptions(
            ansible_core_version=version,
            session_id=session_id,
            collection_specs=collections,
            assess_pause=True,
        ),
    )))
    response = stub.FixSession(iter(commands.get, None), timeout=timeout)
    progress = []
    findings = None
    try:
        for event in response:
            if event.HasField("progress"):
                progress.append(MessageToDict(event.progress, preserving_proto_field_name=True))
            if event.HasField("error"):
                raise RuntimeError(f"{event.error.code}: {event.error.message}")
            if event.HasField("findings"):
                findings = event.findings.violations
                commands.put(engine_pb2.SessionCommand(close=engine_pb2.CloseRequest()))
                commands.put(None)
            if event.HasField("closed") and findings is not None:
                break
        if findings is not None:
            return {
                "target": str(target),
                "ansible_version_requested": version or "server default",
                "collections_requested": collections,
                "rules_enabled": enable,
                "findings": [
                    MessageToDict(v, preserving_proto_field_name=True)
                    for v in findings
                ],
                "progress": progress,
            }
        raise RuntimeError("Session ended before FindingsReady")
    finally:
        commands.put(None)
        response.cancel()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target", type=Path, help="Fixture project or the combined fixtures directory")
    parser.add_argument("--address", default="127.0.0.1:50051", help="Local or port-forwarded APME Engine")
    parser.add_argument("--ansible-version", default="", help="Target ansible-core minor version")
    parser.add_argument("--collection", action="append", default=[], help="Collection spec, repeatable")
    parser.add_argument("--enable", action="append", default=[], help="Explicitly enable a rule, repeatable")
    parser.add_argument("--timeout", type=int, default=300)
    parser.add_argument("--each", action="store_true", help="Scan each fixture directory independently")
    parser.add_argument("--jobs", type=int, default=4, help="Concurrent scans for --each")
    parser.add_argument("--output", type=Path, required=True, help="New or empty report directory")
    args = parser.parse_args()
    target = args.target.resolve()
    if not target.is_dir():
        parser.error("target must be a directory")
    targets = (
        [p.parent for p in sorted(target.glob("*/cases.json"))]
        if args.each else [target]
    )
    if not targets:
        parser.error("no fixture directories found")
    output = args.output.resolve()
    if output.is_relative_to(target):
        parser.error("report directory must be outside the target")
    output.mkdir(parents=True, exist_ok=True)
    if any(output.iterdir()):
        parser.error("report directory must be empty")
    if args.jobs < 1:
        parser.error("--jobs must be positive")

    with grpc.insecure_channel(args.address, options=[
        ("grpc.max_send_message_length", 64 * 1024 * 1024),
        ("grpc.max_receive_message_length", 64 * 1024 * 1024),
    ]) as channel, ThreadPoolExecutor(max_workers=args.jobs) as pool:
        stub = engine_pb2_grpc.EngineStub(channel)

        def scan(project):
            try:
                result = assess(stub, project, args.ansible_version, args.collection, args.timeout, args.enable)
            except (RuntimeError, grpc.RpcError) as exc:
                result = {"target": str(project), "error": str(exc)}
            (output / f"{project.name}.json").write_text(json.dumps(result, indent=2) + "\n")
            if "error" in result:
                print(f"{project.name}: {result['error']}", file=sys.stderr)
                return False
            print(f"{project.name}: {len(result['findings'])} findings", file=sys.stderr)
            return True

        outcomes = list(pool.map(scan, targets))
    return 0 if all(outcomes) else 2


if __name__ == "__main__":
    sys.exit(main())
