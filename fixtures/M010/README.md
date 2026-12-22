# M010

ansible_python_interpreter set to Python 2; dropped in 2.18+.

Validator: **Native**. Scope: **play**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Setup and interpretation

- Use core 2.18 or newer.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`playbook.yml:6`](playbook.yml#L6) | ansible_python_interpreter: "/usr/bin/python2" | Interpreter names Python 2. |
| **hit** | [`playbook.yml:16`](playbook.yml#L16) | ansible_python_interpreter: "/usr/bin/python2.7" | Explicit Python 2 minor version is still unsupported. |
| **clean** | [`playbook.yml:26`](playbook.yml#L26) | ansible_python_interpreter: "/usr/bin/python3" | Explicit Python 3 interpreter. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
