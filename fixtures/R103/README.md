# R103

Task executes content downloaded by a preceding task.

Validator: **Native**. Scope: **task**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **clean** | [`playbook.yml:6`](playbook.yml#L6) | name: Download the static fixture artifact | Finding belongs to subsequent execution, not the download. |
| **hit** | [`playbook.yml:11`](playbook.yml#L11) | name: Invoke the statically sourced artifact | Executes the precise destination of a preceding download even though the source URL is literal. |
| **clean** | [`playbook.yml:15`](playbook.yml#L15) | name: Download the variable fixture artifact | A download alone does not execute its output. |
| **hit** | [`playbook.yml:20`](playbook.yml#L20) | name: Invoke the dynamically sourced artifact | Executes the destination of a preceding templated download. |
| **clean** | [`playbook.yml:24`](playbook.yml#L24) | name: Only inspect the downloaded artifact | Reading metadata is distinct from execution. |
| **clean** | [`playbook.yml:27`](playbook.yml#L27) | name: Invoke a separate similarly named artifact | A substring match does not mean the downloaded file was executed. |
| **clean** | [`playbook.yml:31`](playbook.yml#L31) | name: Invoke an artifact before its download | A download later in the sequence cannot be the source of this execution. |
| **clean** | [`playbook.yml:35`](playbook.yml#L35) | name: Download the later artifact | The preceding execution occurred before this download. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
