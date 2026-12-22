# R104

Download from an unauthorized source.

Validator: **Native**. Scope: **task**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`playbook.yml:6`](playbook.yml#L6) | name: Download over cleartext HTTP | HTTP does not authenticate or encrypt the remote transport. |
| **hit** | [`playbook.yml:11`](playbook.yml#L11) | name: Download over cleartext HTTP with a custom port | A TLS-like port does not change the HTTP scheme. |
| **clean** | [`playbook.yml:16`](playbook.yml#L16) | name: Download over HTTPS | The transfer uses HTTPS. |
| **clean** | [`playbook.yml:21`](playbook.yml#L21) | name: Display a cleartext URL | A URL inside a debug message does not download anything. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
