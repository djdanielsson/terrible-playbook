# L056

Path may match ignore pattern.

Validator: **Native**. Scope: **playbook**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Setup and interpretation

- The catalog does not name a default ignore pattern. Use a deployment policy with a vendor/** ignore-pattern advisory if available. An ingestion exclusion removes a file before it can receive a rule finding.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`vendor/roles/fixture_vendor/tasks/main.yml`](vendor/roles/fixture_vendor/tasks/main.yml) | File or project scope | A vendor path should be identified when the scan's configured ignore policy matches vendor content. |
| **clean** | [`playbook.yml`](playbook.yml) | File or project scope | The root playbook is outside the designated vendor directory. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
