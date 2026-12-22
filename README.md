# M014

Use ansible_facts["name"] instead of injected ansible_* fact variables (removed in 2.24)

Validator: **Native**. Scope: **task**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Setup and interpretation

- Removal is documented for 2.24. Check migration notice with your supported target.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`playbook.yml:6`](playbook.yml#L6) | name: M014 trigger 1 | Injected fact variable is deprecated. |
| **hit** | [`playbook.yml:10`](playbook.yml#L10) | name: M014 trigger 2 | Injected fact is used in a conditional. |
| **clean** | [`playbook.yml:15`](playbook.yml#L15) | name: M014 control 1 | Uses explicit facts lookup. |
| **clean** | [`playbook.yml:19`](playbook.yml#L19) | name: M014 control 2 | Magic variable is distinct from gathered facts. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
