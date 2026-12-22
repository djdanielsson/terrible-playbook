# L067

Set verbosity on debug tasks to avoid noisy production output.

Validator: **OPA**. Scope: **task**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`playbook.yml:6`](playbook.yml#L6) | name: L067 trigger 1 | Default verbosity can be noisy. |
| **hit** | [`playbook.yml:9`](playbook.yml#L9) | name: L067 trigger 2 | The var form also defaults to normal output. |
| **clean** | [`playbook.yml:12`](playbook.yml#L12) | name: L067 control 1 | Explicit verbosity restricts debug output. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
