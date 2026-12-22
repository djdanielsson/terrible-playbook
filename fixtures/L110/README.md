# L110

Debug tasks should not log sensitive variables without no_log.

Validator: **Native**. Scope: **task**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`playbook.yml:6`](playbook.yml#L6) | name: L110 trigger 1 | Debug can expose a sensitive-looking variable. |
| **hit** | [`playbook.yml:10`](playbook.yml#L10) | name: L110 trigger 2 | Debug var form explicitly leaves logging enabled. |
| **clean** | [`playbook.yml:15`](playbook.yml#L15) | name: L110 control 1 | Effective no_log suppresses output. |
| **clean** | [`playbook.yml:20`](playbook.yml#L20) | name: L110 control 2 | Ordinary non-sensitive variable is not a credential. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
