# R404

Expose variable_set for the task.

Validator: **Native**. Scope: **task**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Setup and interpretation

- R404 is disabled by default in the public rule documentation; enable it when the deployment exposes it. The last control checks report contents rather than forbidding audit output entirely.
- With R404 disabled, every anchor should be clean. With it enabled, the constant control may report inherited variables, but must omit both sibling tasks' local variables.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`playbook.yml:6`](playbook.yml#L6) | name: Report the ordinary variable scope | The audit entry should include demo_color and its origin without exposing the scalar value. |
| **hit** | [`playbook.yml:12`](playbook.yml#L12) | name: Report without revealing the private variable | Any emitted audit entry must redact sensitive names and values, preserving no_log. |
| **hit** | [`playbook.yml:19`](playbook.yml#L19) | name: Run without task variables | No task-local variables should appear; a report may still include inherited or built-in variables. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
