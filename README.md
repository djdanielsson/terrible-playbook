# L069

Batch package names in a list instead of looping with item.

Validator: **OPA**. Scope: **task**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`playbook.yml:6`](playbook.yml#L6) | name: L069 trigger 1 | Iterating individual packages loses package transaction batching. |
| **hit** | [`playbook.yml:11`](playbook.yml#L11) | name: L069 trigger 2 | A custom loop variable does not change the package anti-pattern. |
| **clean** | [`playbook.yml:18`](playbook.yml#L18) | name: L069 control 1 | Package manager receives one list. |
| **clean** | [`playbook.yml:22`](playbook.yml#L22) | name: L069 control 2 | Nonpackage iteration is irrelevant. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
