# R107

Package installation with an insecure option.

Validator: **Native**. Scope: **task**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`playbook.yml:6`](playbook.yml#L6) | name: Install without signature checks | Signature checks are explicitly disabled. |
| **hit** | [`playbook.yml:11`](playbook.yml#L11) | name: Install without TLS certificate checks | Certificate verification is explicitly disabled for the remote RPM. |
| **hit** | [`playbook.yml:16`](playbook.yml#L16) | name: Allow an explicit package downgrade | The documented intent treats permission to downgrade as insecure. |
| **clean** | [`playbook.yml:21`](playbook.yml#L21) | name: Preserve all package checks | Explicit secure polarities should not be confused with insecure settings. |
| **clean** | [`playbook.yml:28`](playbook.yml#L28) | name: Use module security defaults | No insecure option is set. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
