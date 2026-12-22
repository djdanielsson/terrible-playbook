# R105

Outbound transfer to a parameterized destination.

Validator: **Native**. Scope: **task**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`playbook.yml:6`](playbook.yml#L6) | name: Send synthetic payload using POST | POST writes data to a destination selected by a variable. |
| **hit** | [`playbook.yml:11`](playbook.yml#L11) | name: Send synthetic payload using PUT | PUT writes data to a destination selected by a variable. |
| **hit** | [`playbook.yml:16`](playbook.yml#L16) | name: Send synthetic payload using PATCH | PATCH writes data to a destination selected by a variable. |
| **clean** | [`playbook.yml:21`](playbook.yml#L21) | name: Send to a fixed receiver | The payload is variable but the destination is fixed. |
| **clean** | [`playbook.yml:26`](playbook.yml#L26) | name: Read through a variable endpoint | GET without a payload is a read, rather than an outbound data transfer in the advisory's sense. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
