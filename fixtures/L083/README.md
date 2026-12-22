# L083

Do not hardcode host group names in roles.

Validator: **Native**. Scope: **task**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`roles/fixture_role/tasks/main.yml:2`](roles/fixture_role/tasks/main.yml#L2) | name: L083 trigger | Role is tied to a hardcoded inventory group. |
| **clean** | [`roles/fixture_role/tasks/main.yml:6`](roles/fixture_role/tasks/main.yml#L6) | name: L083 control | Caller supplies the inventory group through a role setting. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
