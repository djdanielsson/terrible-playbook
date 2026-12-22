# L036

include_vars without when/tags.

Validator: **Native**. Scope: **task**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`playbook.yml:6`](playbook.yml#L6) | name: L036 trigger 1 | Unconditional include has no tag to scope it. |
| **clean** | [`playbook.yml:9`](playbook.yml#L9) | name: L036 control 1 | Conditional include is intentional. |
| **clean** | [`playbook.yml:13`](playbook.yml#L13) | name: L036 control 2 | Tag scopes the include. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
