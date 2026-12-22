# L057

Syntax check via ansible-playbook --syntax-check.

Validator: **Ansible**. Scope: **playbook**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Setup and interpretation

- Syntax check can fail at the playbook level. A valid task in a failing playbook only serves as a control after the bad task is removed.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`playbook.yml:6`](playbook.yml#L6) | name: L057 trigger | An unknown module makes ansible-playbook syntax-check fail. |
| **clean** | [`playbook.yml:8`](playbook.yml#L8) | name: L057 control | This task syntax is valid; remove the bad task in a temporary control run to verify zero L057. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
