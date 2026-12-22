# L049

Loop variable should use prefix (e.g. item_).

Validator: **Native**. Scope: **task**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`playbook.yml:6`](playbook.yml#L6) | name: L049 trigger 1 | Custom loop variable lacks item prefix. |
| **clean** | [`playbook.yml:13`](playbook.yml#L13) | name: L049 control 1 | Explicit loop variable uses the preferred prefix. |
| **clean** | [`playbook.yml:20`](playbook.yml#L20) | name: L049 control 2 | Default item variable is in use. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
