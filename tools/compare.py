#!/usr/bin/env python3
"""Triage isolated or combined APME assessments against fixture case tables."""
import argparse
from collections import Counter
import json
from pathlib import Path
from urllib.parse import unquote


def matches_rule(expected, actual):
    if expected.endswith(":*"):
        return actual.startswith(expected[:-1])
    return expected == actual


def normalized_path(path):
    return unquote(path).replace("\\", "/").removeprefix("./")


def classify(case, findings, formatted, sibling_anchors):
    file_findings = [v for v in findings if not v.get("file") or (
        normalized_path(v["file"]) == case["path"] or
        normalized_path(v["file"]).endswith("/" + case["path"])
    )]
    definite = []
    ambiguous = []
    for v in file_findings:
        if not v.get("file"):
            ambiguous.append(v)
            continue
        if not case["anchor"]:
            definite.append(v)
            continue
        original = v.get("original_yaml", "")
        if not formatted and case.get("line") in {
            v.get("line"), v.get("node_line_start"), v.get("line_range", {}).get("start")
        }:
            definite.append(v)
        elif case["anchor"] in original:
            if any(anchor in original for anchor in sibling_anchors):
                ambiguous.append(v)
            else:
                definite.append(v)
        elif not original and (formatted or not (v.get("line") or v.get("line_range"))):
            ambiguous.append(v)
    if definite:
        return ("hit observed" if case["expect"] == "hit" else "candidate false positive"), definite
    if ambiguous:
        return "review source attribution", ambiguous
    return ("candidate miss" if case["expect"] == "hit" else "clean at reported locations"), []


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("fixtures", type=Path)
    parser.add_argument("report", type=Path, help="Directory of isolated JSON reports or a combined JSON file")
    parser.add_argument("--secrets-enabled", action="store_true")
    args = parser.parse_args()
    combined = json.loads(args.report.read_text()) if args.report.is_file() else None
    summary = Counter()
    rows = []
    for path in sorted(args.fixtures.glob("*/cases.json")):
        spec = json.loads(path.read_text())
        name = path.parent.name
        source = args.report / (name + ".json")
        report = combined or (json.loads(source.read_text()) if source.exists() else {})
        applicable = [
            v for v in report.get("findings", [])
            if matches_rule(spec["id"], v.get("rule_id", ""))
        ]
        if combined:
            applicable = [
                dict(v, file=normalized_path(v["file"]).removeprefix(name + "/"))
                for v in applicable
                if v.get("file") and normalized_path(v["file"]).startswith(name + "/")
            ]
        formatted = any(
            p.get("phase") == "format" and p.get("message", "").startswith("Formatted ")
            for p in report.get("progress", [])
        )
        for case in spec["cases"]:
            if not report:
                status, evidence = "unscanned", []
            elif "error" in report:
                status, evidence = "scan error", []
            elif not spec["implemented"]:
                status, evidence = ("unexpected implemented finding" if applicable else "unimplemented"), applicable
            elif spec["id"] == "SEC:*" and not args.secrets_enabled:
                status, evidence = "requires Gitleaks", []
            elif spec["id"] == "R404" and "R404" not in report.get("rules_enabled", []):
                status, evidence = "requires explicit enablement", []
            else:
                sibling_anchors = [
                    sibling["anchor"] for sibling in spec["cases"]
                    if sibling is not case and sibling["path"] == case["path"] and sibling["anchor"]
                ]
                status, evidence = classify(case, applicable, formatted, sibling_anchors)
            summary[status] += 1
            rows.append({
                "rule": spec["id"],
                "case": case,
                "status": status,
                "evidence": evidence,
            })
    print(json.dumps({"summary": dict(summary), "cases": rows}, indent=2))


if __name__ == "__main__":
    main()
