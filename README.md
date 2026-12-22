# L112

Git and Mercurial tasks should select an explicit version.

Validator: **Native**. Scope: **task**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`playbook.yml:6`](playbook.yml#L6) | name: L112 trigger 1 | GIT uses implicit latest checkout. |
| **hit** | [`playbook.yml:10`](playbook.yml#L10) | name: L112 trigger 2 | HEAD selects a moving target. |
| **hit** | [`playbook.yml:15`](playbook.yml#L15) | name: L112 trigger 3 | Mercurial has no explicit revision or version. |
| **clean** | [`playbook.yml:19`](playbook.yml#L19) | name: L112 control 1 | Version selects an explicit tag. |
| **clean** | [`playbook.yml:24`](playbook.yml#L24) | name: L112 control 2 | Full revision explicitly selects the object. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
