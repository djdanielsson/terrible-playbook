# M022

tree and oneline callback plugins are removed in 2.23; choose an alternative

Validator: **Native**. Scope: **task**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Setup and interpretation

- Removal target is core 2.23. In a clean run use stdout_callback = default and omit tree.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`ansible.cfg:2`](ansible.cfg#L2) | stdout_callback = oneline | Removed callback choice. |
| **hit** | [`ansible.cfg:3`](ansible.cfg#L3) | callbacks_enabled = tree | Removed callback in enabled callbacks. |
| **clean** | [`ansible.cfg:4`](ansible.cfg#L4) | result_format = yaml | Supported output formatting setting is not a removed callback. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
