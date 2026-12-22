# L095

YAML file does not match expected schema structure.

Validator: **Native**. Scope: **playbook**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Setup and interpretation

- The entire file may fail schema validation. Remove the invalid first play in a temporary control copy to check the control independently.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`playbook.yml:4`](playbook.yml#L4) | tasks: | tasks is a mapping but must be a sequence. |
| **clean** | [`playbook.yml:8`](playbook.yml#L8) | name: Named clean fixture play | Second play has correctly structured tasks. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
