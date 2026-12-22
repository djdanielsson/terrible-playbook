# L089

Plugin Python files should include type hints.

Validator: **Native**. Scope: **collection**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Setup and interpretation

- Check the two collection roots as independent targets if your APME deployment discovers only one collection per project. For missing-file diagnostics, associate the finding with the collection root even if it reports a nearby manifest.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`collections/ansible_collections/sample/trigger/plugins/filter/fixture.py`](collections/ansible_collections/sample/trigger/plugins/filter/fixture.py) | File or project scope | Plugin methods and free functions lack type hints. |
| **clean** | [`collections/ansible_collections/sample/control/plugins/filter/fixture.py`](collections/ansible_collections/sample/control/plugins/filter/fixture.py) | File or project scope | Plugin declares both parameter and return annotations. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
