# L078

Use bracket notation for dict key access in Jinja.

Validator: **Native**. Scope: **task**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`playbook.yml:6`](playbook.yml#L6) | name: L078 trigger 1 | Dictionary key is read by dot access. |
| **hit** | [`playbook.yml:10`](playbook.yml#L10) | name: L078 trigger 2 | Nested dictionary keys are also read by dot access. |
| **clean** | [`playbook.yml:14`](playbook.yml#L14) | name: L078 control 1 | Explicit bracket notation. |
| **clean** | [`playbook.yml:18`](playbook.yml#L18) | name: L078 control 2 | No dictionary key access. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
