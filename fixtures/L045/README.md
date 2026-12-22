# L045

Avoid inline environment in tasks.

Validator: **Native**. Scope: **task**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`playbook.yml:9`](playbook.yml#L9) | name: Apply environment inline | Task embeds a literal environment mapping. |
| **clean** | [`playbook.yml:15`](playbook.yml#L15) | name: Use no task environment | No inline environment. |
| **clean** | [`playbook.yml:19`](playbook.yml#L19) | name: Use a variable-backed environment | Configuration comes from a named variable instead of an inline mapping. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
