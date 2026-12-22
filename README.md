# R115

File deletion uses a parameterized path.

Validator: **Native**. Scope: **task**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`playbook.yml:6`](playbook.yml#L6) | name: Remove an entirely variable path | The variable selects the path to delete. |
| **hit** | [`playbook.yml:10`](playbook.yml#L10) | name: Remove an artifact under a variable directory | Only one path segment needs to be variable. |
| **clean** | [`playbook.yml:14`](playbook.yml#L14) | name: Remove an explicitly named fixture artifact | The deletion path is fixed. |
| **clean** | [`playbook.yml:18`](playbook.yml#L18) | name: Ensure a variable directory exists | A variable path alone does not make this a deletion. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
