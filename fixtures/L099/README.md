# L099

Prefer double quotes for YAML string values.

Validator: **Native**. Scope: **playbook**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Setup and interpretation

- The last control asserts a conventional quoting exception. If the product requires double quotes without exception it should be recorded as a spec difference.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`playbook.yml:8`](playbook.yml#L8) | 'single quoted fixture' | Single-quoted simple string is replaceable with double quotes. |
| **clean** | [`playbook.yml:12`](playbook.yml#L12) | "double quoted fixture" | Preferred style is already used. |
| **clean** | [`playbook.yml:16`](playbook.yml#L16) | literal "nested quotes" | Review whether intent exempts strings whose internal quotes would need escaping. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
