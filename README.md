# L092

Avoid loop variable references in task names.

Validator: **Native**. Scope: **task**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`playbook.yml:6`](playbook.yml#L6) | name: Display {{ item }} | Default loop item is interpolated into the task name. |
| **hit** | [`playbook.yml:11`](playbook.yml#L11) | name: Display custom {{ item_color }} | A custom loop variable is also restricted. |
| **clean** | [`playbook.yml:18`](playbook.yml#L18) | name: Display each fixture color | Loop operation has a stable task name. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
