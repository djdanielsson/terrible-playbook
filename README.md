# L059

Argspec validation (mock/patch-based).

Validator: **Ansible**. Scope: **task**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Setup and interpretation

- Use Ansible validator with the baseline core and argspec evaluation enabled. Argument validation should inspect the module without running the playbook.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`playbook.yml:6`](playbook.yml#L6) | name: L059 trigger 1 | A symlink needs src; the runtime argument relationship is unsatisfied. |
| **hit** | [`playbook.yml:10`](playbook.yml#L10) | name: L059 trigger 2 | The value cannot be coerced to the declared list element type. |
| **clean** | [`playbook.yml:15`](playbook.yml#L15) | name: L059 control 1 | Both required link fields are provided. |
| **clean** | [`playbook.yml:20`](playbook.yml#L20) | name: L059 control 2 | All values satisfy the declared integer element type. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
