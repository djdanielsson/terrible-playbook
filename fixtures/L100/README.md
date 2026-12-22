# L100

Variable names must not be Python or Ansible keywords.

Validator: **Native**. Scope: **playbook**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`playbook.yml:6`](playbook.yml#L6) | name: L100 trigger 1 | Python keyword. |
| **hit** | [`playbook.yml:9`](playbook.yml#L9) | name: L100 trigger 2 | Ansible task keyword used as a variable. |
| **clean** | [`playbook.yml:12`](playbook.yml#L12) | name: L100 control 1 | Identifier only contains a keyword as a suffix. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
