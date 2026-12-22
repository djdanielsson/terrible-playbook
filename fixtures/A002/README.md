# A002

Tasks should not use deprecated AAP API endpoints or deprecated ansible.hub modules.

Validator: **Native**. Scope: **task**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Setup and interpretation

- AAP 2.5 introduced gateway paths. Legacy paths and modules are documented as removed in AAP 2.7. The legacy module cases need ansible.hub available. For another clean control on a deployment with ansible.platform installed, replace ansible.hub.ah_token with ansible.platform.token and expect no A002 on the replacement.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`playbook.yml:6`](playbook.yml#L6) | name: A002 trigger 1 | Legacy controller job templates route is deprecated. |
| **hit** | [`playbook.yml:10`](playbook.yml#L10) | name: A002 trigger 2 | Legacy controller inventory route is deprecated. |
| **hit** | [`playbook.yml:14`](playbook.yml#L14) | name: A002 trigger 3 | Legacy Hub collections route is deprecated. |
| **hit** | [`playbook.yml:18`](playbook.yml#L18) | name: A002 trigger 4 | Legacy Hub namespaces route is deprecated. |
| **hit** | [`playbook.yml:22`](playbook.yml#L22) | name: A002 trigger 5 | Deprecated token module should be replaced with ansible.platform.token. |
| **hit** | [`playbook.yml:25`](playbook.yml#L25) | name: A002 trigger 6 | Deprecated user module should be replaced with ansible.platform.user. |
| **clean** | [`playbook.yml:29`](playbook.yml#L29) | name: A002 control 1 | Controller route through AAP gateway. |
| **clean** | [`playbook.yml:33`](playbook.yml#L33) | name: A002 control 2 | Hub route through AAP gateway. |
| **clean** | [`playbook.yml:37`](playbook.yml#L37) | name: A002 control 3 | Gateway controller token API replaces legacy endpoints. |
| **clean** | [`playbook.yml:41`](playbook.yml#L41) | name: A002 control 4 | Unrelated builtin action is clean. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
