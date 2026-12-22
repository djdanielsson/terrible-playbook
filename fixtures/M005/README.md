# M005

Registered variable used in Jinja template may be untrusted in 2.19+.

Validator: **Native**. Scope: **task**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Setup and interpretation

- Target ansible-core 2.19 or later and check the advisory semantics. A positive describes possible trust loss rather than a parser error.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **clean** | [`playbook.yml:6`](playbook.yml#L6) | name: Collect a synthetic command result | Producer does not consume registered output. |
| **hit** | [`playbook.yml:11`](playbook.yml#L11) | name: Render registered output in a template | A template consumes registered output on a trust-sensitive core. |
| **clean** | [`playbook.yml:15`](playbook.yml#L15) | name: Render a local literal in a template | No registered or external variable is used. |
| **clean** | [`playbook.yml:21`](playbook.yml#L21) | name: Render a string resembling the registered name | Literal string does not use Jinja. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
