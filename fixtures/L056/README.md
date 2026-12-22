# L056

Path may match ignore pattern.

Validator: **Native**. Scope: **playbook**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Setup and interpretation

- If the client excludes either directory from ingestion, the subject file is unavailable and cannot produce a rule finding. The combined assessment tool uploads the captured files explicitly. The additional playbook-shaped files are path inputs rather than independent primary entry points.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`__pycache__/playbook.yml`](__pycache__/playbook.yml) | File or project scope | A shipped playbook under __pycache__ matches a documented ignored path. |
| **hit** | [`.ansible/playbook.yml`](.ansible/playbook.yml) | File or project scope | A shipped playbook under .ansible matches a documented ignored path. |
| **clean** | [`playbook.yml`](playbook.yml) | File or project scope | The root file is outside the documented ignore patterns. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
