# R109

Key or configuration change uses a parameterized value.

Validator: **Native**. Scope: **task**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`playbook.yml:6`](playbook.yml#L6) | name: Import an RPM trust key from a variable | The variable chooses the trust anchor. |
| **hit** | [`playbook.yml:10`](playbook.yml#L10) | name: Import an APT trust key with a variable ID | The variable chooses the key ID. |
| **clean** | [`playbook.yml:14`](playbook.yml#L14) | name: Import an RPM trust key from a fixed source | The source is literal. |
| **clean** | [`playbook.yml:18`](playbook.yml#L18) | name: Display the key location | Displaying a value does not change trust configuration. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
