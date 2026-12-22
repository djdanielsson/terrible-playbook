# L018

become_user should have corresponding become.

Validator: **OPA**. Scope: **play**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`playbook.yml:2`](playbook.yml#L2) | name: Select a become user without escalation | A become_user alone does not activate escalation. |
| **hit** | [`playbook.yml:23`](playbook.yml#L23) | name: Disable escalation while selecting a user | An explicit false also leaves the become user ineffective. |
| **clean** | [`playbook.yml:12`](playbook.yml#L12) | name: Select a user with escalation | Escalation is explicitly enabled. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
