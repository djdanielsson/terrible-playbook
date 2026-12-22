# L068

Avoid lineinfile; prefer template, ini_file, or blockinfile.

Validator: **OPA**. Scope: **task**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`playbook.yml:6`](playbook.yml#L6) | name: L068 trigger 1 | Uses lineinfile for configuration. |
| **hit** | [`playbook.yml:11`](playbook.yml#L11) | name: L068 trigger 2 | A removal also uses lineinfile. |
| **clean** | [`playbook.yml:16`](playbook.yml#L16) | name: L068 control 1 | Structured block module is preferred. |
| **clean** | [`playbook.yml:21`](playbook.yml#L21) | name: L068 control 2 | A template manages the entire configuration. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
