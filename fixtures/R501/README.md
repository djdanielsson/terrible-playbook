# R501

Suggest collection/role dependency.

Validator: **Native**. Scope: **collection**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

**Catalog status: unimplemented.** Expect no finding with this ID from the pinned baseline. The hit rows record intended behavior for a future implementation.

## Setup and interpretation

- Planned rule. Expect no R501 output from the pinned baseline; hit expectations describe the intended future behavior. Test with a collection index that knows community.general and a scan environment where it is not installed. Other unresolved-module diagnostics are incidental.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`playbook.yml:6`](playbook.yml#L6) | name: Request an undeclared collection dependency | If the module is unresolved and the catalog identifies its collection, an advisory should suggest community.general. |
| **clean** | [`playbook.yml:13`](playbook.yml#L13) | name: Use an available builtin module | The builtin action requires no collection suggestion. |
| **clean** | [`playbook.yml:17`](playbook.yml#L17) | name: Use an action with no plausible match | An unresolved action alone is insufficient for a collection recommendation when the index has no match. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
