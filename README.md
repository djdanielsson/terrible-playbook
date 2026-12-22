# L115

Molecule configuration does not match the supported profile.

Validator: **Native**. Scope: **collection**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Setup and interpretation

- Scan the whole directory so APME can see the scenario and referenced files. Molecule does not need to be installed or run.
- Other config boundaries include malformed YAML, duplicate keys, and unknown configuration fields.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`molecule/trigger/molecule.yml`](molecule/trigger/molecule.yml) | File or project scope | Provisioner must be a mapping; scalar violates the selected schema. |
| **clean** | [`molecule/control/molecule.yml`](molecule/control/molecule.yml) | File or project scope | Provisioner mapping has supported shape. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
