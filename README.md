# SEC:*

Secret/credential detection (delegated to Gitleaks binary).

Validator: **Gitleaks**. Scope: **task**.
Primary playbook: [playbook.yml](playbook.yml).

These are static fixtures for APME. Do not execute them with Ansible.
The expectations follow the documented intent. Incidental findings from other rules are allowed.
A clean case means this rule should not report the indicated case.

**Optional validator.** The local CLI daemon does not start Gitleaks. Match the relevant concrete `SEC:<detector>` finding in a Gitleaks enabled deployment.

## Setup and interpretation

- Use a deployment with Gitleaks enabled. The credential-shaped value is fabricated and has never been issued. SEC:* represents the family of detectors installed by that deployment. These cases exercise an APME integration boundary, and the deployed provider-specific rules may require their own synthetic vectors.

## Expected results

| Expect | Source | Anchor | Rationale |
| --- | --- | --- | --- |
| **hit** | [`group_vars/all/fixture.yml:2`](group_vars/all/fixture.yml#L2) | fixture_generic_api_key: | A synthetic high-entropy value sits in an API key assignment. The concrete SEC detector ID depends on the deployed ruleset. |
| **clean** | [`group_vars/all/fixture.yml:3`](group_vars/all/fixture.yml#L3) | fixture_placeholder_api_key: | An obvious placeholder should not be classified as a credential. |
| **clean** | [`group_vars/all/fixture.yml:4`](group_vars/all/fixture.yml#L4) | fixture_content_digest: | A full-length content digest is metadata, not an authentication token. |

## Scan

```bash
apme check --json -vv --skip-dep-scan .
```

For initial findings, use the assessment view or the assessment tool on branch `apme/fixtures/all`.
The CLI can format and apply automatic fixes in memory before returning its final findings. Inspect the initial findings, the proposed diff, and the validator diagnostics before interpreting an empty final report.
