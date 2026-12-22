# R401

Report inbound transfer sources.

Validator: **Native**. Scope: **playbook**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Setup and interpretation

- The audit report is scoped to the entire playbook. Check report contents for the negative assertions. As a separate control, remove both remote transfers from a temporary copy and expect no source report.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`playbook.yml`](playbook.yml) | File or project scope | A playbook level audit report should include downloads.invalid/asset and repositories.invalid/example.git; it should omit the local archive path and the unrelated URL in debug output. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
