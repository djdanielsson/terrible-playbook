# M027

Mixing inline k=v arguments with args: mapping is deprecated (2.23)

Validator: **Native**. Scope: **task**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Setup and interpretation

- Deprecation target is core 2.23.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`playbook.yml:6`](playbook.yml#L6) | name: M027 trigger 1 | Inline key=value arguments are mixed with task args. |
| **clean** | [`playbook.yml:10`](playbook.yml#L10) | name: M027 control 1 | Inline-only use does not mix argument styles. |
| **clean** | [`playbook.yml:12`](playbook.yml#L12) | name: M027 control 2 | Structured module mapping does not mix arguments. |
| **clean** | [`playbook.yml:17`](playbook.yml#L17) | name: M027 control 3 | An equals sign in a command operand is not an inline module option. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
