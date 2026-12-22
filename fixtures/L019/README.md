# L019

Playbook should have .yml or .yaml extension.

Validator: **OPA**. Scope: **playbook**.
Primary playbook: [fixture.play](fixture.play).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Setup and interpretation

- Scan the directory and try passing fixture.play directly if directory discovery ignores unknown extensions. In a temporary copy, rename the only playbook to fixture.yaml or fixture.yml and expect no extension diagnostic.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`fixture.play`](fixture.play) | File or project scope | This otherwise valid playbook uses a non-YAML extension. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
