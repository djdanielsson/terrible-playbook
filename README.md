# L094

Do not put dynamic dates in templates; breaks change detection.

Validator: **Native**. Scope: **task**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`templates/changing.j2:1`](templates/changing.j2#L1) | ansible_date_time.iso8601 | Dynamic timestamp makes identical deployments appear changed. |
| **hit** | [`templates/changing.j2:2`](templates/changing.j2#L2) | now(utc=true) | Rendering current time also makes content unstable. |
| **clean** | [`templates/stable.j2:1`](templates/stable.j2#L1) | fixture_release_date | A release date supplied as data stays stable across deployments. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
