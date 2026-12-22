# L064

Avoid meta end_play; prefer meta end_host.

Validator: **OPA**. Scope: **task**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`playbook.yml:6`](playbook.yml#L6) | name: L064 trigger 1 | Ends the entire play. |
| **clean** | [`playbook.yml:8`](playbook.yml#L8) | name: L064 control 1 | Ends the play for only the current host. |
| **clean** | [`playbook.yml:10`](playbook.yml#L10) | name: L064 control 2 | Unrelated meta operation. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
