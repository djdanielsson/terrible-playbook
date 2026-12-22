# R108

Task or play enables privilege escalation.

Validator: **Native**. Scope: **play**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`playbook.yml:2`](playbook.yml#L2) | name: Enable escalation at play level | The whole play enables privilege escalation. |
| **hit** | [`playbook.yml:17`](playbook.yml#L17) | name: Enable escalation at task level | The individual task explicitly turns escalation on. |
| **clean** | [`playbook.yml:22`](playbook.yml#L22) | name: Explicitly disable task escalation | A task with become false does not request escalation. |
| **clean** | [`playbook.yml:12`](playbook.yml#L12) | name: Explicitly disable play escalation | An explicit false play setting is also a negative control. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
