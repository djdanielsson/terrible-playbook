# L021

Set mode explicitly for file/copy/template.

Validator: **OPA**. Scope: **task**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`playbook.yml:6`](playbook.yml#L6) | name: L021 trigger 1 | New files can inherit an unsafe default. |
| **hit** | [`playbook.yml:10`](playbook.yml#L10) | name: L021 trigger 2 | New directory has no explicit mode. |
| **hit** | [`playbook.yml:14`](playbook.yml#L14) | name: L021 trigger 3 | Rendered file has no explicit mode. |
| **clean** | [`playbook.yml:18`](playbook.yml#L18) | name: L021 control 1 | Mode is specified explicitly. |
| **clean** | [`playbook.yml:23`](playbook.yml#L23) | name: L021 control 2 | No permission needs to be established for a path being deleted. |
| **clean** | [`playbook.yml:27`](playbook.yml#L27) | name: L021 control 3 | Preserve explicitly chooses the source mode. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
