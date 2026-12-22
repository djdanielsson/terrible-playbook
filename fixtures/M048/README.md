# M048

Prefer ansible.builtin when a non-builtin FQCN has a builtin equivalent.

Validator: **Ansible**. Scope: **task**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Setup and interpretation

- Collection redirects depend on installed metadata. The legacy namespace probe assumes there is no local copy override.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`playbook.yml:6`](playbook.yml#L6) | name: M048 trigger 1 | A non-builtin qualified name duplicates the builtin copy action. |
| **hit** | [`playbook.yml:10`](playbook.yml#L10) | name: M048 trigger 2 | A nonbuiltin spelling should resolve to a builtin equivalent where collection routing exists. |
| **clean** | [`playbook.yml:14`](playbook.yml#L14) | name: M048 control 1 | Already uses builtin spelling. |
| **clean** | [`playbook.yml:18`](playbook.yml#L18) | name: M048 control 2 | Collection module has no interchangeable builtin equivalent. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
