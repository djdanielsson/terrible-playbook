# L032

Variable redefinition may cause confusion.

Validator: **Native**. Scope: **task**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **clean** | [`playbook.yml:6`](playbook.yml#L6) | name: L032 initial definition | First definition is not a redefinition. |
| **hit** | [`playbook.yml:9`](playbook.yml#L9) | name: L032 repeated definition | The same variable is assigned a different value again. |
| **clean** | [`playbook.yml:12`](playbook.yml#L12) | name: L032 guarded or distinct control | A different variable name does not redefine the first. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
