# R402

Report variables used at end of sequence.

Validator: **Native**. Scope: **play**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Setup and interpretation

- This is informational output. Inspect reported variable provenance and redaction as well as finding presence.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`playbook.yml:2`](playbook.yml#L2) | name: Report variables consumed by this play | Audit should identify the visible variable used by this play. Sensitive data under no_log must stay redacted. |
| **clean** | [`playbook.yml:19`](playbook.yml#L19) | name: Use only a literal in a separate play | This play does not consume the first play's variable and should not receive a cross-play variable report. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
