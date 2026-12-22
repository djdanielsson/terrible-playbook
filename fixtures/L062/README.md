# L062

Use YAML-style module arguments, not key=value one-liners.

Validator: **OPA**. Scope: **task**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`playbook.yml:6`](playbook.yml#L6) | name: L062 trigger 1 | Key=value module options are inline. |
| **clean** | [`playbook.yml:8`](playbook.yml#L8) | name: L062 control 1 | Named YAML arguments are used. |
| **clean** | [`playbook.yml:13`](playbook.yml#L13) | name: L062 control 2 | Embedded equals is command data, not inline module options. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
