# L106

set_fact with loop and when is a scaling anti-pattern.

Validator: **OPA**. Scope: **task**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`playbook.yml:6`](playbook.yml#L6) | name: L106 trigger 1 | Computes facts in a per-item conditional loop. |
| **clean** | [`playbook.yml:11`](playbook.yml#L11) | name: L106 control 1 | Processes the list in one action with a filter. |
| **clean** | [`playbook.yml:14`](playbook.yml#L14) | name: L106 control 2 | Conditional without a loop avoids the combined anti-pattern. |
| **clean** | [`playbook.yml:18`](playbook.yml#L18) | name: L106 control 3 | A different action is outside set_fact-specific guidance. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
