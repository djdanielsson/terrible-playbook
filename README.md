# R111

Role import uses a parameterized role name.

Validator: **Native**. Scope: **task**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`playbook.yml:6`](playbook.yml#L6) | name: Dynamically include a selected role | A variable selects the role to load. |
| **hit** | [`playbook.yml:9`](playbook.yml#L9) | name: Statically import a selected role | Even a statically resolvable template chooses a role via a variable. |
| **clean** | [`playbook.yml:14`](playbook.yml#L14) | name: Load a fixed role with a variable input | The role name is fixed despite passing variable data. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
