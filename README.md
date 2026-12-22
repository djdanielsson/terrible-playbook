# L058

Argspec validation (docstring-based).

Validator: **Ansible**. Scope: **task**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Setup and interpretation

- Ansible validator and installed core module docs are required. L059 may also report some argument errors.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`playbook.yml:6`](playbook.yml#L6) | name: L058 trigger 1 | Option is absent from the documented copy argspec. |
| **hit** | [`playbook.yml:12`](playbook.yml#L12) | name: L058 trigger 2 | Value is outside the documented state choices. |
| **clean** | [`playbook.yml:16`](playbook.yml#L16) | name: L058 control 1 | Copy uses supported options. |
| **clean** | [`playbook.yml:21`](playbook.yml#L21) | name: L058 control 2 | The state is valid. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
