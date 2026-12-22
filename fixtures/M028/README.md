# M028

first_found lookup auto-splitting paths on delimiters is deprecated (2.23)

Validator: **OPA**. Scope: **task**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Setup and interpretation

- Deprecation target is core 2.23. Lookup expressions are never run.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`playbook.yml:6`](playbook.yml#L6) | name: M028 trigger 1 | Comma-separated string needs the deprecated splitting behavior. |
| **hit** | [`playbook.yml:10`](playbook.yml#L10) | name: M028 trigger 2 | Colon-separated path list relies on splitting. |
| **clean** | [`playbook.yml:14`](playbook.yml#L14) | name: M028 control 1 | List supplies each filename directly. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
