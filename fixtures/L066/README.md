# L066

Do not mix roles and tasks in the same play.

Validator: **OPA**. Scope: **play**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`playbook.yml:2`](playbook.yml#L2) | name: Check role fixture | Play contains both roles and tasks. |
| **clean** | [`playbook.yml:13`](playbook.yml#L13) | name: Roles only fixture | Roles without tasks. |
| **clean** | [`playbook.yml:19`](playbook.yml#L19) | name: Named clean fixture play | Tasks without roles. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
