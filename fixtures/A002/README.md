# A002

Tasks should not use deprecated AAP API endpoints or deprecated ansible.hub modules.

Validator: **Native**. Scope: **task**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Setup and interpretation

- Automation Hub deprecations depend on the installed collection baseline. The URI cases stand independently.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`playbook.yml:6`](playbook.yml#L6) | name: A002 trigger 1 | Legacy controller API version. |
| **hit** | [`playbook.yml:10`](playbook.yml#L10) | name: A002 trigger 2 | The old Automation Hub namespace represents deprecated Hub content. |
| **clean** | [`playbook.yml:14`](playbook.yml#L14) | name: A002 control 1 | Current standalone controller API version. |
| **clean** | [`playbook.yml:18`](playbook.yml#L18) | name: A002 control 2 | Current gateway controller route. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
