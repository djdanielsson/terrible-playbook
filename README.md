# L023

Consider whether run_once is appropriate.

Validator: **OPA**. Scope: **play**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`playbook.yml:2`](playbook.yml#L2) | name: Use run once at play level | Play scope may skip work on other hosts. |
| **hit** | [`playbook.yml:16`](playbook.yml#L16) | name: Show once under task setting | Task scope also limits execution to one host. |
| **clean** | [`playbook.yml:21`](playbook.yml#L21) | name: Show once flag disabled | False does not limit execution. |
| **clean** | [`playbook.yml:26`](playbook.yml#L26) | name: Show on every host | No run_once override. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
