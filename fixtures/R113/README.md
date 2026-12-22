# R113

Package installation uses a parameterized package name.

Validator: **Native**. Scope: **task**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`playbook.yml:6`](playbook.yml#L6) | name: Install a variable package | The package name is selected by a variable. |
| **hit** | [`playbook.yml:10`](playbook.yml#L10) | name: Install a mixed package list | A single parameterized element makes the package set variable. |
| **clean** | [`playbook.yml:14`](playbook.yml#L14) | name: Install fixed packages | All package names are literals. |
| **clean** | [`playbook.yml:18`](playbook.yml#L18) | name: Remove a variable package | Package removal is outside the documented installation advisory. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
