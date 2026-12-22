# M029

Inventory scripts must include _meta.hostvars in JSON output (enforced in 2.23)

Validator: **Native**. Scope: **playbook**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Setup and interpretation

- Enforcement target is core 2.23. Inventory scripts are scanned as source text and must never be executed by this suite.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`inventory_missing_meta.py:3`](inventory_missing_meta.py#L3) | print( | Example inventory JSON is missing _meta.hostvars. |
| **hit** | [`inventory_missing_hostvars.py:3`](inventory_missing_hostvars.py#L3) | print( | An empty _meta is also missing hostvars. |
| **clean** | [`inventory_with_hostvars.py:3`](inventory_with_hostvars.py#L3) | print( | Required _meta.hostvars mapping is present. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
