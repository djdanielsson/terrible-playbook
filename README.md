# L050

Variable names: lowercase, underscores.

Validator: **Native**. Scope: **task**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`playbook.yml:6`](playbook.yml#L6) | name: L050 trigger 1 | CamelCase with uppercase characters. |
| **hit** | [`playbook.yml:9`](playbook.yml#L9) | name: L050 trigger 2 | All capitals is not lowercase snake case. |
| **clean** | [`playbook.yml:12`](playbook.yml#L12) | name: L050 control 1 | Valid lowercase snake case. |
| **clean** | [`playbook.yml:15`](playbook.yml#L15) | name: L050 control 2 | A numeric suffix is allowed in a valid identifier. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
