# L011

Avoid literal true/false in when.

Validator: **OPA**. Scope: **task**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`playbook.yml:6`](playbook.yml#L6) | name: L011 trigger 1 | Always-true literal has no gating value. |
| **hit** | [`playbook.yml:11`](playbook.yml#L11) | name: L011 trigger 2 | Always-false literal disables the task unconditionally. |
| **clean** | [`playbook.yml:16`](playbook.yml#L16) | name: L011 control 1 | Uses a computed condition. |
| **clean** | [`playbook.yml:21`](playbook.yml#L21) | name: L011 control 2 | Compares application data rather than using a Boolean literal as the whole condition. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
