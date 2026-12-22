# R106

Inbound transfer from a parameterized source.

Validator: **Native**. Scope: **task**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`playbook.yml:6`](playbook.yml#L6) | name: Download from an entirely variable URL | The incoming source is selected by a variable. |
| **hit** | [`playbook.yml:11`](playbook.yml#L11) | name: Download from a templated URL path | Pinning a hostname still leaves the incoming artifact variable. |
| **hit** | [`playbook.yml:16`](playbook.yml#L16) | name: Clone a variable repository | Repository checkout is an inbound transfer. |
| **clean** | [`playbook.yml:21`](playbook.yml#L21) | name: Download to a variable destination | Destination templating leaves the inbound source fixed. |
| **clean** | [`playbook.yml:26`](playbook.yml#L26) | name: Read the status of a local fixture | A local file check is not a transfer. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
