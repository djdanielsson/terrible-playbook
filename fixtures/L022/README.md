# L022

Shell with pipe should set set -o pipefail.

Validator: **OPA**. Scope: **task**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`playbook.yml:6`](playbook.yml#L6) | name: L022 trigger 1 | The last command can hide failure of an upstream pipe stage. |
| **hit** | [`playbook.yml:10`](playbook.yml#L10) | name: L022 trigger 2 | Additional stages do not eliminate the failure masking. |
| **clean** | [`playbook.yml:14`](playbook.yml#L14) | name: L022 control 1 | A Bash pipeline enables pipefail. |
| **clean** | [`playbook.yml:20`](playbook.yml#L20) | name: L022 control 2 | Quoted pipe is data rather than a pipeline. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
