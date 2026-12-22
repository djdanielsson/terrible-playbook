# M047

Inventory plugin disable_lookups argument has no effect (removed in 2.23)

Validator: **Native**. Scope: **inventory**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Setup and interpretation

- Static Python source only. Core API deprecation is version-dependent.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`plugins/inventory/example_hit.py:10`](plugins/inventory/example_hit.py#L10) | self._set_composite_vars({}, variables, 'fixture_host', disable_lookups=False) | No-op inventory plugin option is set explicitly. |
| **clean** | [`plugins/inventory/example_clean.py:10`](plugins/inventory/example_clean.py#L10) | self._set_composite_vars({}, variables, 'fixture_host') | No obsolete option is supplied. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
