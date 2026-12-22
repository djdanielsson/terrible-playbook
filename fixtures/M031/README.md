# M031

Register sensitive-looking string values with register_secret for output masking (ansible-core 2.22+).

Validator: **Native**. Scope: **task**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Setup and interpretation

- Requires target ansible-core >=2.22. Only synthetic marker values and reserved .invalid endpoints are used.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`playbook.yml:6`](playbook.yml#L6) | name: M031 trigger 1 | no_log masks this task result but does not register the assigned sensitive string. |
| **hit** | [`playbook.yml:10`](playbook.yml#L10) | name: M031 trigger 2 | The extracted token is assigned without registering it for masking. |
| **clean** | [`playbook.yml:17`](playbook.yml#L17) | name: M031 control 1 | Explicit filter registers the assigned token for masking. |
| **clean** | [`playbook.yml:21`](playbook.yml#L21) | name: M031 control 2 | The dictionary-form register masks the extracted token. |
| **clean** | [`playbook.yml:28`](playbook.yml#L28) | name: M031 control 3 | An ordinary variable name does not suggest a secret. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
