# L007

Prefer command when no shell features needed.

Validator: **OPA**. Scope: **task**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`playbook.yml:6`](playbook.yml#L6) | name: L007 trigger 1 | This command needs no shell parsing. |
| **hit** | [`playbook.yml:10`](playbook.yml#L10) | name: L007 trigger 2 | The quoted pipe is literal text, so no pipeline is needed. |
| **clean** | [`playbook.yml:14`](playbook.yml#L14) | name: L007 control 1 | An actual pipeline needs a shell. |
| **clean** | [`playbook.yml:20`](playbook.yml#L20) | name: L007 control 2 | Redirection requires a shell. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
