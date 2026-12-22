# M004

Removed module — tombstoned module that raises AnsiblePluginRemovedError.

Validator: **Ansible**. Scope: **task**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Setup and interpretation

- Use modern core with include tombstone metadata. The hipchat variant needs collection versions retaining tombstone metadata; an unknown action without a tombstone only demonstrates unresolved-module behavior. Syntax errors can coexist.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`playbook.yml:6`](playbook.yml#L6) | name: M004 trigger 1 | Removed include should produce a tombstone when current core supplies removal metadata. |
| **hit** | [`playbook.yml:8`](playbook.yml#L8) | name: M004 trigger 2 | An old action may carry redirect or tombstone metadata depending on installed community.general. |
| **clean** | [`playbook.yml:11`](playbook.yml#L11) | name: M004 control 1 | Maintained replacement is not removed. |
| **clean** | [`playbook.yml:14`](playbook.yml#L14) | name: M004 control 2 | Available module with no tombstone. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
