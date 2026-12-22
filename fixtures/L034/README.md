# L034

Lower-precedence override may be unused.

Validator: **Native**. Scope: **inventory**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`group_vars/all.yml:2`](group_vars/all.yml#L2) | fixture_color: | The same host gets a higher-precedence group or host value; the all-level value may be unused for the scanned host. |
| **clean** | [`group_vars/all.yml:3`](group_vars/all.yml#L3) | fixture_port: | No higher-precedence group redefines this setting. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
