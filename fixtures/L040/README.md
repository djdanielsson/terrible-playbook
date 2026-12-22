# L040

YAML should not contain tabs; use spaces.

Validator: **Native**. Scope: **playbook**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Setup and interpretation

- For a separate parser-boundary run, replace indentation before the named task with a tab in a temporary copy. A syntax diagnostic may accompany the style diagnostic.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`playbook.yml:10`](playbook.yml#L10) | embedded	tab | A source tab violates the literal no-tabs convention while the comment keeps YAML parseable. |
| **clean** | [`playbook.yml:6`](playbook.yml#L6) | name: Show fixture label | Ordinary space-indented YAML is clean. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
