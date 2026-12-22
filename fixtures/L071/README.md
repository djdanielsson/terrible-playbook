# L071

Consider using template instead of copy with Jinja content.

Validator: **OPA**. Scope: **task**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`playbook.yml:6`](playbook.yml#L6) | name: L071 trigger 1 | Copy renders inline Jinja in content. |
| **hit** | [`playbook.yml:11`](playbook.yml#L11) | name: L071 trigger 2 | A Jinja statement also makes content dynamic. |
| **clean** | [`playbook.yml:16`](playbook.yml#L16) | name: L071 control 1 | Literal copy content needs no template. |
| **clean** | [`playbook.yml:21`](playbook.yml#L21) | name: L071 control 2 | Dedicated template module renders Jinja. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
