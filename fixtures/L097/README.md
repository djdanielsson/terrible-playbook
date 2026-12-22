# L097

Task names should be unique within a play.

Validator: **Native**. Scope: **playbook**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`playbook.yml:12`](playbook.yml#L12) | msg: alternate | The second occurrence reuses a task name inside the same play. Earlier occurrence may be reported as part of the same duplicate set. |
| **clean** | [`playbook.yml:14`](playbook.yml#L14) | name: Unique task label | No other task in this play has this name. |
| **clean** | [`playbook.yml:18`](playbook.yml#L18) | name: Reuse a name in a different play | Scope resets at each play; its independently reused task name is clean. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
