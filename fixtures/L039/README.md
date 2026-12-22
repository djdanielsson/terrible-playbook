# L039

Variable use may be undefined.

Validator: **Native**. Scope: **task**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`playbook.yml:6`](playbook.yml#L6) | name: L039 trigger 1 | No visible definition exists. |
| **hit** | [`playbook.yml:10`](playbook.yml#L10) | name: L039 trigger 2 | A later assignment cannot initialize this earlier use. |
| **clean** | [`playbook.yml:14`](playbook.yml#L14) | name: L039 control 1 | This task creates a fact without reading it. |
| **clean** | [`playbook.yml:17`](playbook.yml#L17) | name: L039 control 2 | The fact is defined by a preceding task. |
| **clean** | [`playbook.yml:21`](playbook.yml#L21) | name: L039 control 3 | An undefined optional value has an explicit fallback. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
