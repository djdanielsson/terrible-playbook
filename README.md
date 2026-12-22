# L006

Use dedicated module instead of command.

Validator: **OPA**. Scope: **task**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`playbook.yml:6`](playbook.yml#L6) | name: L006 trigger 1 | A dedicated file module can create the directory. |
| **hit** | [`playbook.yml:10`](playbook.yml#L10) | name: L006 trigger 2 | A dedicated service module can start a service. |
| **clean** | [`playbook.yml:14`](playbook.yml#L14) | name: L006 control 1 | The dedicated module is used. |
| **clean** | [`playbook.yml:19`](playbook.yml#L19) | name: L006 control 2 | There is no system state to manage with a dedicated Ansible module. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
