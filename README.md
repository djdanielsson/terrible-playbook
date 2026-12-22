# M047

Inventory plugin disable_lookups argument has no effect (removed in 2.23)

Validator: **Native**. Scope: **inventory**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Setup and interpretation

- Target ansible-core >=2.23. The M040 fixture covers Python plugin calls separately.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`inventory/legacy_true.yml:3`](inventory/legacy_true.yml#L3) | disable_lookups: true | Deprecated top-level constructed inventory option even when true. |
| **hit** | [`inventory/legacy_false.yml:3`](inventory/legacy_false.yml#L3) | disable_lookups: false | Deprecated option even when false. |
| **clean** | [`inventory/current.yml:3`](inventory/current.yml#L3) | compose: | Constructed inventory omits the obsolete setting. |
| **clean** | [`inventory/static.yml:2`](inventory/static.yml#L2) | disable_lookups: | Static inventory uses the same spelling as a group name, not a plugin option. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
