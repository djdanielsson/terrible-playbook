# M001

FQCN resolution — module resolved to a different canonical name.

Validator: **Ansible**. Scope: **task**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Setup and interpretation

- Run against installed ansible-core, with no project-local module shadowing the debug action.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`playbook.yml:6`](playbook.yml#L6) | name: M001 trigger 1 | Core resolves this short name to ansible.builtin.debug. |
| **hit** | [`playbook.yml:9`](playbook.yml#L9) | name: M001 trigger 2 | Compatibility-qualified action may resolve to a different canonical name without a local override. |
| **clean** | [`playbook.yml:12`](playbook.yml#L12) | name: M001 control 1 | Already uses the canonical name. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
