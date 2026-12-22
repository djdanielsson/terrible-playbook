# L082

Template source files should use .j2 extension.

Validator: **Native**. Scope: **task**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`playbook.yml:6`](playbook.yml#L6) | name: L082 trigger 1 | Jinja template source lacks the .j2 extension. |
| **clean** | [`playbook.yml:11`](playbook.yml#L11) | name: L082 control 1 | Jinja template clearly marked with .j2. |
| **clean** | [`playbook.yml:16`](playbook.yml#L16) | name: L082 control 2 | Static copy source does not need the template suffix. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
