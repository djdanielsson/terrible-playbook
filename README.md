# L010

Use failed_when or register instead of ignore_errors.

Validator: **OPA**. Scope: **task**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`playbook.yml:6`](playbook.yml#L6) | name: L010 trigger 1 | The task broadly ignores failures. |
| **clean** | [`playbook.yml:11`](playbook.yml#L11) | name: L010 control 1 | An explicitly false ignore flag retains error handling. |
| **clean** | [`playbook.yml:16`](playbook.yml#L16) | name: L010 control 2 | A specific failure rule preserves meaningful errors. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
