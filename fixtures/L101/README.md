# L101

Variable names must not collide with Ansible reserved names.

Validator: **Native**. Scope: **playbook**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`playbook.yml:6`](playbook.yml#L6) | name: L101 trigger 1 | Variable name is reserved by Ansible. |
| **hit** | [`playbook.yml:9`](playbook.yml#L9) | name: L101 trigger 2 | Ansible reserves the groups variable. |
| **clean** | [`playbook.yml:12`](playbook.yml#L12) | name: L101 control 1 | Namespaced variable does not collide. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
