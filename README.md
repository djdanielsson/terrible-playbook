# L093

Do not override role defaults/vars with set_fact.

Validator: **Native**. Scope: **task**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`roles/fixture_role/tasks/main.yml:2`](roles/fixture_role/tasks/main.yml#L2) | name: L093 trigger | set_fact overwrites a predefined role default. |
| **clean** | [`roles/fixture_role/tasks/main.yml:5`](roles/fixture_role/tasks/main.yml#L5) | name: L093 control | Uses a dedicated internal fact instead. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
