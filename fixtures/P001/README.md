# P001

Validate module name (Ansible required).

Validator: **Ansible**. Scope: **task**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

**Catalog status: unimplemented.** Expect no finding with this ID from the pinned baseline. The hit rows record intended behavior for a future implementation.

## Setup and interpretation

- Legacy policy entry is marked unimplemented in the catalog. Expect no P-rule ID on the pinned revision; a hit encodes the intended policy. Ansible validator may report the corresponding modern lint ID.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`playbook.yml:6`](playbook.yml#L6) | name: P001 trigger | No installed module supplies this action. |
| **clean** | [`playbook.yml:8`](playbook.yml#L8) | name: P001 control | Builtin module is available. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
