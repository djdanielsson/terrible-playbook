# M023

follow_redirects: yes/no (string) is deprecated in url lookup; use true/false boolean (2.22)

Validator: **OPA**. Scope: **task**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Setup and interpretation

- These lookup expressions are scan text only. Deprecation target is core 2.22.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`playbook.yml:6`](playbook.yml#L6) | name: M023 trigger 1 | Deprecated string yes value. |
| **hit** | [`playbook.yml:10`](playbook.yml#L10) | name: M023 trigger 2 | Deprecated string no value. |
| **clean** | [`playbook.yml:14`](playbook.yml#L14) | name: M023 control 1 | Boolean true replaces string yes. |
| **clean** | [`playbook.yml:18`](playbook.yml#L18) | name: M023 control 2 | Boolean false replaces string no. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
