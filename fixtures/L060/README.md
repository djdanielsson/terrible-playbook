# L060

Line too long (exceeds 160 characters).

Validator: **Native**. Scope: **playbook**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`playbook.yml:12`](playbook.yml#L12) | column count 161 | The line is 161 characters, above 160. |
| **hit** | [`playbook.yml:13`](playbook.yml#L13) | column count 200 | The line is 200 characters, above 160. |
| **clean** | [`playbook.yml:10`](playbook.yml#L10) | column count 159 | The line is 159 characters, within the documented 160 limit. |
| **clean** | [`playbook.yml:11`](playbook.yml#L11) | column count 160 | The line is 160 characters, within the documented 160 limit. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
