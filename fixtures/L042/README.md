# L042

Play/block has high task count.

Validator: **Native**. Scope: **play**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Setup and interpretation

- The catalog does not state a cutoff. The examples intentionally bracket it without assuming a validator threshold.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`playbook.yml:11`](playbook.yml#L11) | name: Oversized fixture play | A single play contains 120 tasks and is a high task-count candidate. |
| **clean** | [`playbook.yml:2`](playbook.yml#L2) | name: Short fixture play | One task cannot be a high task count. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
