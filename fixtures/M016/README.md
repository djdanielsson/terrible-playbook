# M016

Empty when: conditional is deprecated; remove it or add an explicit condition (2.23)

Validator: **OPA**. Scope: **task**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Setup and interpretation

- Deprecation target is core 2.23.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`playbook.yml:6`](playbook.yml#L6) | name: M016 trigger 1 | Explicit null conditional. |
| **hit** | [`playbook.yml:11`](playbook.yml#L11) | name: M016 trigger 2 | An empty conditional string contains no expression. |
| **clean** | [`playbook.yml:16`](playbook.yml#L16) | name: M016 control 1 | No when field is allowed. |
| **clean** | [`playbook.yml:20`](playbook.yml#L20) | name: M016 control 2 | An actual condition is provided. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
