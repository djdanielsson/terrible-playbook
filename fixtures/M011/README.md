# M011

Network module may require collection upgrade for 2.19+ compatibility.

Validator: **OPA**. Scope: **collection**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Setup and interpretation

- Test with target core 2.19 or newer. Install the chosen versions of cisco.ios and arista.eos and record them in results. No device is present.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`playbook.yml:6`](playbook.yml#L6) | name: M011 trigger 1 | Network collection may need upgraded compatibility on 2.19. |
| **hit** | [`playbook.yml:9`](playbook.yml#L9) | name: M011 trigger 2 | Independent network collection supplies the same compatibility boundary. |
| **clean** | [`playbook.yml:12`](playbook.yml#L12) | name: M011 control 1 | Built-in debug is not a network collection module. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
