# L020

mode should be string with leading zero.

Validator: **OPA**. Scope: **task**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`playbook.yml:6`](playbook.yml#L6) | name: L020 trigger 1 | Unquoted decimal mode is ambiguous. |
| **hit** | [`playbook.yml:11`](playbook.yml#L11) | name: L020 trigger 2 | Leading zero alone still leaves a YAML number. |
| **hit** | [`playbook.yml:16`](playbook.yml#L16) | name: L020 trigger 3 | Quoted numeric string lacks the preferred leading zero. |
| **clean** | [`playbook.yml:21`](playbook.yml#L21) | name: L020 control 1 | Leading-zero octal is quoted. |
| **clean** | [`playbook.yml:26`](playbook.yml#L26) | name: L020 control 2 | Symbolic mode is explicit and unambiguous. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
