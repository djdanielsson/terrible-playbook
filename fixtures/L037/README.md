# L037

Module name could not be resolved by ansible-core.

Validator: **Ansible**. Scope: **task**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Setup and interpretation

- The unknown action may also trigger a parser or syntax-check diagnostic. A bare name avoids requiring a nonexistent Galaxy collection just to exercise module resolution.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`playbook.yml:6`](playbook.yml#L6) | name: L037 trigger | The unqualified action cannot resolve to any installed module. |
| **clean** | [`playbook.yml:8`](playbook.yml#L8) | name: L037 control | Core debug resolves. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
