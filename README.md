# L009

Avoid comparison to empty string in when.

Validator: **OPA**. Scope: **task**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`playbook.yml:6`](playbook.yml#L6) | name: L009 trigger 1 | Equality against an empty string. |
| **hit** | [`playbook.yml:11`](playbook.yml#L11) | name: L009 trigger 2 | Inequality against an empty string. |
| **clean** | [`playbook.yml:16`](playbook.yml#L16) | name: L009 control 1 | Length check is explicit. |
| **clean** | [`playbook.yml:21`](playbook.yml#L21) | name: L009 control 2 | A comparison to a nonempty sentinel is allowed. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
