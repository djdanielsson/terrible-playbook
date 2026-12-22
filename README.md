# L070

Jinja in task names should only appear at the end of the name string.

Validator: **OPA**. Scope: **task**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`playbook.yml:6`](playbook.yml#L6) | name: Render {{ fixture_color }} configuration | Literal text follows a Jinja expression in the name. |
| **clean** | [`playbook.yml:10`](playbook.yml#L10) | name: Configure {{ fixture_color }} | Expression is at the end. |
| **clean** | [`playbook.yml:14`](playbook.yml#L14) | name: Configure a fixed color | No Jinja. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
