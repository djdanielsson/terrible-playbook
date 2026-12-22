# L013

command/shell/raw need changed_when or creates/removes.

Validator: **OPA**. Scope: **task**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`playbook.yml:6`](playbook.yml#L6) | name: L013 trigger 1 | No condition identifies changes. |
| **hit** | [`playbook.yml:9`](playbook.yml#L9) | name: L013 trigger 2 | Shell lacks a change guard. |
| **hit** | [`playbook.yml:12`](playbook.yml#L12) | name: L013 trigger 3 | Raw lacks a change guard. |
| **clean** | [`playbook.yml:14`](playbook.yml#L14) | name: L013 control 1 | Read-only command explicitly reports unchanged. |
| **clean** | [`playbook.yml:18`](playbook.yml#L18) | name: L013 control 2 | creates constrains execution. |
| **clean** | [`playbook.yml:22`](playbook.yml#L22) | name: L013 control 3 | removes constrains execution. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
