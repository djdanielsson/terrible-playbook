# L047

Set no_log for password-like parameters.

Validator: **Native**. Scope: **task**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`playbook.yml:6`](playbook.yml#L6) | name: L047 trigger 1 | Password-like parameter has no log protection. |
| **hit** | [`playbook.yml:11`](playbook.yml#L11) | name: L047 trigger 2 | Explicit false does not protect password output. |
| **clean** | [`playbook.yml:17`](playbook.yml#L17) | name: L047 control 1 | Explicit true masks task output. |
| **clean** | [`playbook.yml:23`](playbook.yml#L23) | name: L047 control 2 | No password-like input. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
