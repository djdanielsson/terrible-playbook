# L076

Use ansible_facts bracket notation instead of injected fact variables.

Validator: **Native**. Scope: **task**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`playbook.yml:6`](playbook.yml#L6) | name: L076 trigger 1 | Uses an injected flat fact. |
| **hit** | [`playbook.yml:10`](playbook.yml#L10) | name: L076 trigger 2 | Flat fact reference in a conditional. |
| **clean** | [`playbook.yml:15`](playbook.yml#L15) | name: L076 control 1 | Bracket notation accesses the facts dict. |
| **clean** | [`playbook.yml:19`](playbook.yml#L19) | name: L076 control 2 | Ansible magic variable is not an injected gathered fact. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
