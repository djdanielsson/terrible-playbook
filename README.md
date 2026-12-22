# L084

Task names in included sub-task files should use a prefix.

Validator: **Native**. Scope: **task**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`tasks/configure.yml:2`](tasks/configure.yml#L2) | name: Display without prefix | Included task name has no subfile prefix. |
| **clean** | [`tasks/configure.yml:5`](tasks/configure.yml#L5) | configure \| Display with prefix | Task prefix identifies the included file. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
