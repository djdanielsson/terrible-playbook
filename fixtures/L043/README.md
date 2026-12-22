# L043

Bare variable in with_* loop directive; use {{ var }}.

Validator: **Native**. Scope: **task**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`playbook.yml:6`](playbook.yml#L6) | name: L043 trigger 1 | A variable is passed as a bare string to a legacy loop. |
| **hit** | [`playbook.yml:11`](playbook.yml#L11) | name: L043 trigger 2 | Another with_* directive uses a bare variable. |
| **clean** | [`playbook.yml:16`](playbook.yml#L16) | name: L043 control 1 | Jinja expresses the variable reference explicitly. |
| **clean** | [`playbook.yml:21`](playbook.yml#L21) | name: L043 control 2 | Literal list is not a bare variable. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
