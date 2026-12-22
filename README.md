# R118

Task downloads from an external source (inbound transfer).

Validator: **OPA**. Scope: **task**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`playbook.yml:6`](playbook.yml#L6) | name: Download a remote asset | External download is reportable even when HTTPS is used. |
| **hit** | [`playbook.yml:11`](playbook.yml#L11) | name: Download a potentially remote asset | A templated source could point outside the managed environment. |
| **hit** | [`playbook.yml:16`](playbook.yml#L16) | name: Clone an external repository | Git transfers content in from an external origin. |
| **clean** | [`playbook.yml:21`](playbook.yml#L21) | name: Extract a local archive | The archive path is local to the target host. |
| **clean** | [`playbook.yml:26`](playbook.yml#L26) | name: Copy a local fixture | No data comes from an external source. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
