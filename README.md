# L046

Avoid raw/command/shell without args key.

Validator: **Native**. Scope: **task**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`playbook.yml:6`](playbook.yml#L6) | name: L046 trigger 1 | Free-form command lacks args. |
| **hit** | [`playbook.yml:9`](playbook.yml#L9) | name: L046 trigger 2 | Free-form shell lacks args. |
| **hit** | [`playbook.yml:12`](playbook.yml#L12) | name: L046 trigger 3 | Raw lacks args. |
| **clean** | [`playbook.yml:15`](playbook.yml#L15) | name: L046 control 1 | Explicit args are provided. |
| **clean** | [`playbook.yml:20`](playbook.yml#L20) | name: L046 control 2 | Named module parameters already express structured arguments; document if intent instead requires the literal args task keyword. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
