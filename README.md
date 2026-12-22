# M006

become with ignore_errors will not catch timeout in 2.19+.

Validator: **OPA**. Scope: **task**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Setup and interpretation

- Use ansible-core 2.19 or later.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`playbook.yml:6`](playbook.yml#L6) | name: M006 trigger 1 | Privilege escalation and blanket ignore_errors coexist. |
| **clean** | [`playbook.yml:12`](playbook.yml#L12) | name: M006 control 1 | No become timeout is possible in this task. |
| **clean** | [`playbook.yml:18`](playbook.yml#L18) | name: M006 control 2 | Task has no expectation that ignore_errors catches escalation timeout. |
| **clean** | [`playbook.yml:24`](playbook.yml#L24) | name: M006 control 3 | No escalation is enabled. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
