# L051

Jinja spacing: {{ var }} not {{var}}.

Validator: **Native**. Scope: **task**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`playbook.yml:6`](playbook.yml#L6) | name: L051 trigger 1 | Both Jinja expression boundaries lack spaces. |
| **hit** | [`playbook.yml:10`](playbook.yml#L10) | name: L051 trigger 2 | Closing delimiter lacks space. |
| **clean** | [`playbook.yml:14`](playbook.yml#L14) | name: L051 control 1 | Spaces enclose the expression. |
| **clean** | [`playbook.yml:18`](playbook.yml#L18) | name: L051 control 2 | Single braces are not Jinja delimiters. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
