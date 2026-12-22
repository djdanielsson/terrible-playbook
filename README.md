# R117

Role is from Galaxy/external source.

Validator: **Native**. Scope: **role**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Setup and interpretation

- Both roles are local fixture stubs so the scan never needs to download a role. The distinction is the simulated provenance.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`playbook.yml:6`](playbook.yml#L6) | role: vendor_fixture | The role has Galaxy provenance metadata and represents an external dependency. |
| **clean** | [`playbook.yml:7`](playbook.yml#L7) | role: fixture_role | The role is local and lacks Galaxy provenance metadata. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
