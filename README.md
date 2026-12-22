# A001

Tasks should use named_url instead of hardcoded template IDs.

Validator: **Native**. Scope: **task**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`playbook.yml:6`](playbook.yml#L6) | name: A001 trigger 1 | The numeric template ID is tied to one controller. |
| **hit** | [`playbook.yml:10`](playbook.yml#L10) | name: A001 trigger 2 | Workflow templates also use environment-specific IDs. |
| **clean** | [`playbook.yml:14`](playbook.yml#L14) | name: A001 control 1 | The named URL identifies the template by name and organization. |
| **clean** | [`playbook.yml:18`](playbook.yml#L18) | name: A001 control 2 | A numeric inventory ID is not a template ID. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
