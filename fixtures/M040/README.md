# M040

Python inventory plugin calls _compose() with the removed disable_lookups keyword.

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
| **hit** | [`plugins/inventory/example_hit.py:10`](plugins/inventory/example_hit.py#L10) | self._compose("fixture_color", variables, disable_lookups=True) | Call uses the removed disable_lookups parameter. |
| **clean** | [`plugins/inventory/example_clean.py:10`](plugins/inventory/example_clean.py#L10) | self._compose("fixture_color", variables) | Call omits the removed parameter. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
