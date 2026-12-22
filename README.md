# L098

YAML files should not have duplicate mapping keys.

Validator: **Native**. Scope: **playbook**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Setup and interpretation

- Duplicate YAML keys are intentional. For a control-only scan, remove the invalid first play in a temporary copy.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`playbook.yml:9`](playbook.yml#L9) | msg: second | Same mapping contains two msg keys. |
| **clean** | [`playbook.yml:11`](playbook.yml#L11) | name: Control play can reuse keys in different mappings | The same key in different mappings is allowed. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
