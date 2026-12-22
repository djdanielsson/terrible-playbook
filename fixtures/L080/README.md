# L080

Internal role variables should be prefixed with _ (underscore).

Validator: **Native**. Scope: **task**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`roles/fixture_role/tasks/main.yml:2`](roles/fixture_role/tasks/main.yml#L2) | name: L080 trigger | Internal role variable is assigned without underscore prefix. |
| **clean** | [`roles/fixture_role/tasks/main.yml:5`](roles/fixture_role/tasks/main.yml#L5) | name: L080 control | Private role variable is underscore prefixed. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
