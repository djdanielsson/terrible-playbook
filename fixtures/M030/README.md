# M030

Conditional expressions that fail Jinja2 parsing will error in 2.23 instead of being silently ignored

Validator: **Native**. Scope: **task**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Setup and interpretation

- Runtime enforcement target is core 2.23.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`playbook.yml:6`](playbook.yml#L6) | name: M030 trigger 1 | Incomplete parenthesized expression fails parsing. |
| **hit** | [`playbook.yml:11`](playbook.yml#L11) | name: M030 trigger 2 | One list element contains an unclosed bracket. |
| **clean** | [`playbook.yml:18`](playbook.yml#L18) | name: M030 control 1 | Balanced expression. |
| **clean** | [`playbook.yml:23`](playbook.yml#L23) | name: M030 control 2 | Parenthesis inside a string literal is valid. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
