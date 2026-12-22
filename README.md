# M003

Module redirect — module name was redirected to a new FQCN.

Validator: **Ansible**. Scope: **task**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Setup and interpretation

- These checks require the target core to expose redirect metadata for the names shown. An alias without a routing redirect may only emit M001.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`playbook.yml:6`](playbook.yml#L6) | name: M003 trigger 1 | On current core the yum compatibility route points to dnf. |
| **hit** | [`playbook.yml:10`](playbook.yml#L10) | name: M003 trigger 2 | On core versions with a systemd redirect, the canonical module is systemd_service. |
| **clean** | [`playbook.yml:14`](playbook.yml#L14) | name: M003 control 1 | Uses the canonical target directly. |
| **clean** | [`playbook.yml:18`](playbook.yml#L18) | name: M003 control 2 | Uses the canonical target directly. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
