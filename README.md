# M025

Third-party strategy plugins are deprecated; only ansible.builtin strategies are supported (2.23)

Validator: **OPA**. Scope: **play**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Setup and interpretation

- Removal target is core 2.23. Plugin is deliberately not installed for this static scan.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`playbook.yml:5`](playbook.yml#L5) | strategy: mitogen_linear | Third-party strategy selection is deprecated. |
| **clean** | [`playbook.yml:14`](playbook.yml#L14) | strategy: ansible.builtin.linear | Builtin strategy remains supported. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
