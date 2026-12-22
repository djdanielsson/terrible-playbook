# R101

Task executes a parameterized command.

Validator: **Native**. Scope: **task**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`playbook.yml:6`](playbook.yml#L6) | name: Run a variable selected command | The command itself comes from a variable. |
| **hit** | [`playbook.yml:10`](playbook.yml#L10) | name: Pass a variable to a fixed command | The command string still incorporates a variable. |
| **hit** | [`playbook.yml:14`](playbook.yml#L14) | name: Pass a variable through argument vector | An argument-vector form still executes a parameterized command. |
| **clean** | [`playbook.yml:18`](playbook.yml#L18) | name: Run a fixed command | Neither the executable nor arguments are templated. |
| **clean** | [`playbook.yml:22`](playbook.yml#L22) | name: Display a variable | Rendering a variable in debug does not execute it. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
