# R112

Taskfile import uses a parameterized path.

Validator: **Native**. Scope: **task**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`playbook.yml:6`](playbook.yml#L6) | name: Import a task file selected by a variable | Import uses a templated task file path. |
| **hit** | [`playbook.yml:10`](playbook.yml#L10) | name: Include a task file selected by a variable | Dynamic include also loads a task file from a parameterized path. |
| **clean** | [`playbook.yml:13`](playbook.yml#L13) | name: Import a fixed task file with variables | Variable input does not change the import path. |
| **clean** | [`playbook.yml:17`](playbook.yml#L17) | name: Include a fixed task file | The dynamic include mechanism has a literal target. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
