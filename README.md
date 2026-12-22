# M015

Use ansible_play_batch instead of deprecated play_hosts variable (removed in 2.23)

Validator: **Native**. Scope: **task**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`playbook.yml:6`](playbook.yml#L6) | name: M015 trigger 1 | Legacy play_hosts magic variable. |
| **hit** | [`playbook.yml:10`](playbook.yml#L10) | name: M015 trigger 2 | A loop also consumes the deprecated variable. |
| **clean** | [`playbook.yml:15`](playbook.yml#L15) | name: M015 control 1 | Current equivalent. |
| **clean** | [`playbook.yml:19`](playbook.yml#L19) | name: M015 control 2 | Literal label does not read the variable. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
