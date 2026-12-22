# M026

Inventory variable names must be valid Python identifiers (enforced in 2.23)

Validator: **Native**. Scope: **task**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Setup and interpretation

- Enforcement target is core 2.23.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`inventory.yml:5`](inventory.yml#L5) | fixture-color: | Hyphen is invalid in a Python identifier. |
| **hit** | [`inventory.yml:6`](inventory.yml#L6) | 9fixture: | Leading digit is invalid in a Python identifier. |
| **clean** | [`inventory.yml:7`](inventory.yml#L7) | fixture_color2: | Identifier permits underscores and a nonleading digit. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
