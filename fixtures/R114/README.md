# R114

File operation uses a parameterized path or source.

Validator: **Native**. Scope: **task**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`playbook.yml:6`](playbook.yml#L6) | name: Copy from a variable source | The variable selects the source file. |
| **hit** | [`playbook.yml:11`](playbook.yml#L11) | name: Copy to a variable destination | The variable selects the target file. |
| **hit** | [`playbook.yml:16`](playbook.yml#L16) | name: Create a variable directory | File operation targets a variable path. |
| **hit** | [`playbook.yml:21`](playbook.yml#L21) | name: Deploy a variable template | The template filename is variable. |
| **clean** | [`playbook.yml:26`](playbook.yml#L26) | name: Copy variable content to a fixed path | The data is variable but all paths are fixed. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
