# L091

Use | bool for bare variables in when conditions.

Validator: **Native**. Scope: **task**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`playbook.yml:6`](playbook.yml#L6) | name: L091 trigger 1 | A bare variable can be a nonboolean value. |
| **hit** | [`playbook.yml:11`](playbook.yml#L11) | name: L091 trigger 2 | Condition lists can contain a bare variable too. |
| **clean** | [`playbook.yml:18`](playbook.yml#L18) | name: L091 control 1 | Boolean filter explicitly converts the value. |
| **clean** | [`playbook.yml:23`](playbook.yml#L23) | name: L091 control 2 | Comparison yields a boolean without a filter. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
