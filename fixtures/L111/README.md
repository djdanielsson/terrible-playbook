# L111

Inventory group names should not contain hyphens.

Validator: **Native**. Scope: **inventory**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`inventory.yml:4`](inventory.yml#L4) | east-fixture: | YAML inventory group name contains a hyphen. |
| **hit** | [`hosts.ini:1`](hosts.ini#L1) | [west-fixture] | INI group name also contains a hyphen. |
| **clean** | [`inventory.yml:7`](inventory.yml#L7) | apme_fixture_hosts: | Underscore in group name is valid. |
| **clean** | [`hosts.ini:2`](hosts.ini#L2) | host-with-dashes | Hyphens in host names are allowed and do not describe groups. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
