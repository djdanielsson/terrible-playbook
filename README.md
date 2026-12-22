# L061

Use true/false for booleans, not yes/no/True/False.

Validator: **OPA**. Scope: **task**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`playbook.yml:6`](playbook.yml#L6) | name: L061 trigger 1 | Unquoted yes is a YAML legacy boolean. |
| **hit** | [`playbook.yml:11`](playbook.yml#L11) | name: L061 trigger 2 | Mixed-case false is noncanonical. |
| **clean** | [`playbook.yml:16`](playbook.yml#L16) | name: L061 control 1 | Canonical boolean. |
| **clean** | [`playbook.yml:21`](playbook.yml#L21) | name: L061 control 2 | Quoted message yes is a string, not a boolean. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
