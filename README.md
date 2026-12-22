# L085

Use explicit role_path prefix in include paths within roles.

Validator: **Native**. Scope: **task**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`roles/fixture_role/tasks/main.yml:2`](roles/fixture_role/tasks/main.yml#L2) | name: L085 trigger | Role task file include uses an implicit relative path. |
| **clean** | [`roles/fixture_role/tasks/main.yml:4`](roles/fixture_role/tasks/main.yml#L4) | name: L085 control | Role path is explicit. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
