# M009

with_* loops are deprecated; use loop instead.

Validator: **OPA**. Scope: **task**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`playbook.yml:6`](playbook.yml#L6) | name: M009 trigger 1 | Legacy with_items directive. |
| **hit** | [`playbook.yml:11`](playbook.yml#L11) | name: M009 trigger 2 | Templating a list does not modernize the directive. |
| **clean** | [`playbook.yml:16`](playbook.yml#L16) | name: M009 control 1 | Using loop with an explicit list. |
| **clean** | [`playbook.yml:21`](playbook.yml#L21) | name: M009 control 2 | No loop. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
