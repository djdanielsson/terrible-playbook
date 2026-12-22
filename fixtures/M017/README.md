# M017

action: with a mapping value is deprecated; use string form or module key directly (2.23)

Validator: **OPA**. Scope: **task**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Setup and interpretation

- Deprecation target is core 2.23.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`playbook.yml:6`](playbook.yml#L6) | name: M017 trigger 1 | Action value is a mapping. |
| **clean** | [`playbook.yml:10`](playbook.yml#L10) | name: M017 control 1 | String action remains supported. |
| **clean** | [`playbook.yml:12`](playbook.yml#L12) | name: M017 control 2 | Direct module key is supported. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
