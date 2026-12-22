# APME rule intent fixtures

This suite extends terrible-playbook with one isolated fixture branch per catalog entry and a combined project. The catalog baseline is APME commit `b899ae55f6f7d955e239439f70ce366eab63e308`. There are 167 catalog entries across Native, OPA, Ansible and Gitleaks.

Use APME for static assessment. **Do not execute the fixture playbooks, roles, or inventory scripts.** These fixtures deliberately contain unsafe configuration, unresolved actions, and invalid Ansible input. Hostnames and data are synthetic.

See the [validation run](VALIDATION.md) for the observed baseline and examples to investigate.

## Scan the fixtures

| Validation goal | Input |
| --- | --- |
| One rule with a small, isolated snapshot | Branch `apme/fixtures/rule/<id>` using lowercase, for example `apme/fixtures/rule/l007`. Use `sec` for the SEC:* family. |
| Every fixture in one scan | `fixtures/`. Its [combined playbook](fixtures/playbook.yml) imports the conventional entrypoints. Each rule retains its own subtree so inventory names and role support files remain identifiable. |
| Interactions within a single playbook and role | [integration/](integration/README.md) |
| Review the intended cases, setup and locations | Per rule README files linked in the catalog table below. The corresponding `cases.json` records the same expectations in machine-readable form. |

```bash
apme check --json -vv --skip-dep-scan fixtures/
apme check --json -vv --skip-dep-scan integration/
```

The CLI exit status describes the scan, so exit 1 is normal when findings remain. The CLI may format and propose automatic fixes before reporting its final findings. It may therefore show no remaining violations even when an intent case triggered. Open the interactive assessment view before accepting fixes or capture that view through the local Engine API:

```bash
apme daemon start
python tools/assess.py fixtures/ --ansible-version 2.20 --output /tmp/apme-fixtures-combined
python tools/assess.py fixtures/ --ansible-version 2.20 --each --output /tmp/apme-fixtures-isolated
python tools/assess.py integration/ --ansible-version 2.20 --output /tmp/apme-fixtures-integration
```

Run the assessment tool using the Python environment with the pinned APME client installed. Pass `--address` for a local port forward and `--collection namespace.name:version` for a versioned collection prerequisite. Output directories must be empty or new. The tool captures the assessment gate before approving fixes. In-memory formatting can still precede assessment. Use task names and returned source context when formatting shifts a line number. The tool skips dependency-health validators and scans the supplied content without applying any patch.

The combined playbook imports 162 primary playbooks. L019, L095, L098, M019 and M020 remain in the uploaded tree as standalone source probes for unusual extensions, malformed structure, duplicate keys, or unusual YAML tags. Run those individually to separate their parsing behavior from the combined entrypoint. A full combined upload can still limit validation because it includes project Python, unavailable collections, and intentionally unresolved actions.

## Compare locations

```bash
python tools/compare.py fixtures/ /tmp/apme-fixtures-isolated > /tmp/apme-fixtures-triage.json
```

For a combined scan, pass its JSON file in place of the report directory. The comparison is a triage aid. It matches the target rule and source, then uses original node text or a source line where formatting did not run. Findings with ambiguous attribution need review. Some checks report an aggregate payload or require a separate control run, as noted in their README. Version-specific prerequisites and incomplete validator coverage can also explain a candidate miss.

## Interpret findings

- Each hit is a hypothesis based on rule intent. A clean control applies only to the documented ID at the named location. Other rules can legitimately report the same task.
- Compare source, task or play name, and reported finding. For file or project findings, use the relevant file or subtree. Missing objects are represented by a reference or a manifest in the parent directory.
- Compare isolated and combined assessments to spot scoping problems. Deliberate syntax errors, missing dependencies, and version-specific removals may change how much of the combined project can be checked. Read incomplete coverage diagnostics before counting misses.
- P001 through P004 and R501 are catalogued without implementations. Their expected cases describe future intent and should emit no corresponding ID on the pinned revision.
- SEC:* is a detector family. The case set exercises APME's Gitleaks integration with fabricated fixture data, and provider-specific detectors may need more vectors. Use a deployment with Gitleaks enabled.
- A single ansible-core and collection environment cannot exercise every migration or metadata case. Follow the rule's notes and repeat at each relevant version. R404 may require explicit enablement.
- Case tables encode representative positives, negatives and boundaries where documented. They are a starting point for regression coverage. An absent product definition for thresholds, defaults, or exact selectors is called out where it affects interpretation.

## Catalog

| Rule | Validator | Intent |
| --- | --- | --- |
| [A001](fixtures/A001/README.md) | Native | Tasks should use named_url instead of hardcoded template IDs. |
| [A002](fixtures/A002/README.md) | Native | Tasks should not use deprecated AAP API endpoints or deprecated ansible.hub modules. |
| [L003](fixtures/L003/README.md) | OPA | Each play should have a name. |
| [L004](fixtures/L004/README.md) | OPA | Do not use deprecated modules. |
| [L005](fixtures/L005/README.md) | OPA | Community collection module detected; use certified or validated collections. |
| [L006](fixtures/L006/README.md) | OPA | Use dedicated module instead of command. |
| [L007](fixtures/L007/README.md) | OPA | Prefer command when no shell features needed. |
| [L008](fixtures/L008/README.md) | OPA | Use delegate_to: localhost instead of local_action. |
| [L009](fixtures/L009/README.md) | OPA | Avoid comparison to empty string in when. |
| [L010](fixtures/L010/README.md) | OPA | Use failed_when or register instead of ignore_errors. |
| [L011](fixtures/L011/README.md) | OPA | Avoid literal true/false in when. |
| [L012](fixtures/L012/README.md) | OPA | Avoid state=latest; pin package versions. |
| [L013](fixtures/L013/README.md) | OPA | command/shell/raw need changed_when or creates/removes. |
| [L014](fixtures/L014/README.md) | OPA | Use notify/handler instead of when: result.changed. |
| [L015](fixtures/L015/README.md) | OPA | Avoid Jinja in when; use variables. |
| [L016](fixtures/L016/README.md) | OPA | pause without seconds/minutes prompts for input. |
| [L017](fixtures/L017/README.md) | OPA | Avoid relative path in src. |
| [L018](fixtures/L018/README.md) | OPA | become_user should have corresponding become. |
| [L019](fixtures/L019/README.md) | OPA | Playbook should have .yml or .yaml extension. |
| [L020](fixtures/L020/README.md) | OPA | mode should be string with leading zero. |
| [L021](fixtures/L021/README.md) | OPA | Set mode explicitly for file/copy/template. |
| [L022](fixtures/L022/README.md) | OPA | Shell with pipe should set set -o pipefail. |
| [L023](fixtures/L023/README.md) | OPA | Consider whether run_once is appropriate. |
| [L024](fixtures/L024/README.md) | OPA | Task should have a name. |
| [L025](fixtures/L025/README.md) | OPA | Task/play name should start with uppercase. |
| [L026](fixtures/L026/README.md) | Native | Tasks should use FQCN for modules. |
| [L027](fixtures/L027/README.md) | Native | Roles should have meta/main.yml with metadata. |
| [L031](fixtures/L031/README.md) | Native | File permission may be insecure. |
| [L032](fixtures/L032/README.md) | Native | Variable redefinition may cause confusion. |
| [L033](fixtures/L033/README.md) | Native | Overriding vars without conditions. |
| [L034](fixtures/L034/README.md) | Native | Lower-precedence override may be unused. |
| [L035](fixtures/L035/README.md) | Native | set_fact with random in args. |
| [L036](fixtures/L036/README.md) | Native | include_vars without when/tags. |
| [L037](fixtures/L037/README.md) | Ansible | Module name could not be resolved by ansible-core. |
| [L038](fixtures/L038/README.md) | Native | Role could not be resolved. |
| [L039](fixtures/L039/README.md) | Native | Variable use may be undefined. |
| [L040](fixtures/L040/README.md) | Native | YAML should not contain tabs; use spaces. |
| [L041](fixtures/L041/README.md) | Native | Task keys should follow canonical order (e.g. name before module). |
| [L042](fixtures/L042/README.md) | Native | Play/block has high task count. |
| [L043](fixtures/L043/README.md) | Native | Bare variable in with_* loop directive; use {{ var }}. |
| [L044](fixtures/L044/README.md) | Native | Set state explicitly where it matters. |
| [L045](fixtures/L045/README.md) | Native | Avoid inline environment in tasks. |
| [L046](fixtures/L046/README.md) | Native | Avoid raw/command/shell without args key. |
| [L047](fixtures/L047/README.md) | Native | Set no_log for password-like parameters. |
| [L048](fixtures/L048/README.md) | Native | copy with remote_src should set owner. |
| [L049](fixtures/L049/README.md) | Native | Loop variable should use prefix (e.g. item_). |
| [L050](fixtures/L050/README.md) | Native | Variable names: lowercase, underscores. |
| [L051](fixtures/L051/README.md) | Native | Jinja spacing: {{ var }} not {{var}}. |
| [L052](fixtures/L052/README.md) | Native | Galaxy version in meta should be semantic. |
| [L053](fixtures/L053/README.md) | Native | Role meta should have valid structure. |
| [L054](fixtures/L054/README.md) | Native | Role meta galaxy_info should include galaxy_tags. |
| [L055](fixtures/L055/README.md) | Native | Role meta video_links should be valid URLs. |
| [L056](fixtures/L056/README.md) | Native | Path may match ignore pattern. |
| [L057](fixtures/L057/README.md) | Ansible | Syntax check via ansible-playbook --syntax-check. |
| [L058](fixtures/L058/README.md) | Ansible | Argspec validation (docstring-based). |
| [L059](fixtures/L059/README.md) | Ansible | Argspec validation (mock/patch-based). |
| [L060](fixtures/L060/README.md) | Native | Line too long (exceeds 160 characters). |
| [L061](fixtures/L061/README.md) | OPA | Use true/false for booleans, not yes/no/True/False. |
| [L062](fixtures/L062/README.md) | OPA | Use YAML-style module arguments, not key=value one-liners. |
| [L063](fixtures/L063/README.md) | OPA | Block should have a name. |
| [L064](fixtures/L064/README.md) | OPA | Avoid meta end_play; prefer meta end_host. |
| [L065](fixtures/L065/README.md) | OPA | Play names should not contain Jinja expressions. |
| [L066](fixtures/L066/README.md) | OPA | Do not mix roles and tasks in the same play. |
| [L067](fixtures/L067/README.md) | OPA | Set verbosity on debug tasks to avoid noisy production output. |
| [L068](fixtures/L068/README.md) | OPA | Avoid lineinfile; prefer template, ini_file, or blockinfile. |
| [L069](fixtures/L069/README.md) | OPA | Batch package names in a list instead of looping with item. |
| [L070](fixtures/L070/README.md) | OPA | Jinja in task names should only appear at the end of the name string. |
| [L071](fixtures/L071/README.md) | OPA | Consider using template instead of copy with Jinja content. |
| [L072](fixtures/L072/README.md) | OPA | Consider setting backup true on template/copy tasks. |
| [L073](fixtures/L073/README.md) | Native | YAML should use 2-space indentation. |
| [L074](fixtures/L074/README.md) | Native | Role names should not contain dashes. |
| [L076](fixtures/L076/README.md) | Native | Use ansible_facts bracket notation instead of injected fact variables. |
| [L077](fixtures/L077/README.md) | Native | Roles should have meta/argument_specs.yml for fail-fast parameter validation. |
| [L078](fixtures/L078/README.md) | Native | Use bracket notation for dict key access in Jinja. |
| [L079](fixtures/L079/README.md) | Native | Role defaults/vars should be prefixed with the role name. |
| [L080](fixtures/L080/README.md) | Native | Internal role variables should be prefixed with _ (underscore). |
| [L081](fixtures/L081/README.md) | Native | Do not number roles or playbooks. |
| [L082](fixtures/L082/README.md) | Native | Template source files should use .j2 extension. |
| [L083](fixtures/L083/README.md) | Native | Do not hardcode host group names in roles. |
| [L084](fixtures/L084/README.md) | Native | Task names in included sub-task files should use a prefix. |
| [L085](fixtures/L085/README.md) | Native | Use explicit role_path prefix in include paths within roles. |
| [L086](fixtures/L086/README.md) | Native | Avoid playbook/play vars for routine config; use inventory vars. |
| [L087](fixtures/L087/README.md) | Native | Collection root should have a LICENSE or COPYING file. |
| [L088](fixtures/L088/README.md) | Native | Collection root should contain a README file. |
| [L089](fixtures/L089/README.md) | Native | Plugin Python files should include type hints. |
| [L090](fixtures/L090/README.md) | Native | Plugin entry files should be small; move helpers to module_utils. |
| [L091](fixtures/L091/README.md) | Native | Use &#124; bool for bare variables in when conditions. |
| [L092](fixtures/L092/README.md) | Native | Avoid loop variable references in task names. |
| [L093](fixtures/L093/README.md) | Native | Do not override role defaults/vars with set_fact. |
| [L094](fixtures/L094/README.md) | Native | Do not put dynamic dates in templates; breaks change detection. |
| [L095](fixtures/L095/README.md) | Native | YAML file does not match expected schema structure. |
| [L096](fixtures/L096/README.md) | Native | meta/runtime.yml should declare requires_ansible. |
| [L097](fixtures/L097/README.md) | Native | Task names should be unique within a play. |
| [L098](fixtures/L098/README.md) | Native | YAML files should not have duplicate mapping keys. |
| [L099](fixtures/L099/README.md) | Native | Prefer double quotes for YAML string values. |
| [L100](fixtures/L100/README.md) | Native | Variable names must not be Python or Ansible keywords. |
| [L101](fixtures/L101/README.md) | Native | Variable names must not collide with Ansible reserved names. |
| [L102](fixtures/L102/README.md) | Native | Do not set read-only Ansible variables. |
| [L103](fixtures/L103/README.md) | Native | Collection should have a CHANGELOG file. |
| [L104](fixtures/L104/README.md) | Native | Collection should have meta/runtime.yml. |
| [L105](fixtures/L105/README.md) | Native | galaxy.yml should have a repository key. |
| [L106](fixtures/L106/README.md) | OPA | set_fact with loop and when is a scaling anti-pattern. |
| [L110](fixtures/L110/README.md) | Native | Debug tasks should not log sensitive variables without no_log. |
| [L111](fixtures/L111/README.md) | Native | Inventory group names should not contain hyphens. |
| [L112](fixtures/L112/README.md) | Native | Git and Mercurial tasks should select an explicit version. |
| [L113](fixtures/L113/README.md) | Native | Role names should use lowercase letters, digits, and underscores. |
| [L114](fixtures/L114/README.md) | Native | Collection version must be valid semantic version 1.0.0 or newer. |
| [L115](fixtures/L115/README.md) | Native | Molecule configuration does not match the supported profile. |
| [L116](fixtures/L116/README.md) | Native | Molecule file reference is unavailable in the scan. |
| [L117](fixtures/L117/README.md) | Native | Molecule scenario sequence contains an invalid action. |
| [L118](fixtures/L118/README.md) | Native | Molecule validation needs additional context. |
| [L119](fixtures/L119/README.md) | Native | Molecule scenario playbook has invalid YAML or play structure. |
| [M001](fixtures/M001/README.md) | Ansible | FQCN resolution — module resolved to a different canonical name. |
| [M002](fixtures/M002/README.md) | Ansible | Deprecated module — module has deprecation metadata. |
| [M003](fixtures/M003/README.md) | Ansible | Module redirect — module name was redirected to a new FQCN. |
| [M004](fixtures/M004/README.md) | Ansible | Removed module — tombstoned module that raises AnsiblePluginRemovedError. |
| [M005](fixtures/M005/README.md) | Native | Registered variable used in Jinja template may be untrusted in 2.19+. |
| [M006](fixtures/M006/README.md) | OPA | become with ignore_errors will not catch timeout in 2.19+. |
| [M008](fixtures/M008/README.md) | OPA | Bare include is removed in 2.19+; use include_tasks or import_tasks. |
| [M009](fixtures/M009/README.md) | OPA | with_* loops are deprecated; use loop instead. |
| [M010](fixtures/M010/README.md) | Native | ansible_python_interpreter set to Python 2; dropped in 2.18+. |
| [M011](fixtures/M011/README.md) | OPA | Network module may require collection upgrade for 2.19+ compatibility. |
| [M014](fixtures/M014/README.md) | Native | Use ansible_facts["name"] instead of injected ansible_* fact variables (removed in 2.24) |
| [M015](fixtures/M015/README.md) | Native | Use ansible_play_batch instead of deprecated play_hosts variable (removed in 2.23) |
| [M016](fixtures/M016/README.md) | OPA | Empty when: conditional is deprecated; remove it or add an explicit condition (2.23) |
| [M017](fixtures/M017/README.md) | OPA | action: with a mapping value is deprecated; use string form or module key directly (2.23) |
| [M018](fixtures/M018/README.md) | OPA | paramiko_ssh connection plugin is deprecated; use ssh connection instead (removed in 2.21) |
| [M019](fixtures/M019/README.md) | Native | !!omap and !!pairs YAML tags are deprecated; standard YAML mappings preserve order in Python 3.7+ (2.23) |
| [M020](fixtures/M020/README.md) | Native | Use !vault instead of deprecated !vault-encrypted tag (2.23) |
| [M021](fixtures/M021/README.md) | OPA | Empty args: keyword on a task is deprecated; remove it (2.23) |
| [M022](fixtures/M022/README.md) | Native | tree and oneline callback plugins are removed in 2.23; choose an alternative |
| [M023](fixtures/M023/README.md) | OPA | follow_redirects: yes/no (string) is deprecated in url lookup; use true/false boolean (2.22) |
| [M024](fixtures/M024/README.md) | OPA | include_vars ignore_files must be a list, not a string (2.24) |
| [M025](fixtures/M025/README.md) | OPA | Third-party strategy plugins are deprecated; only ansible.builtin strategies are supported (2.23) |
| [M026](fixtures/M026/README.md) | Native | Inventory variable names must be valid Python identifiers (enforced in 2.23) |
| [M027](fixtures/M027/README.md) | Native | Mixing inline k=v arguments with args: mapping is deprecated (2.23) |
| [M028](fixtures/M028/README.md) | OPA | first_found lookup auto-splitting paths on delimiters is deprecated (2.23) |
| [M029](fixtures/M029/README.md) | Native | Inventory scripts must include _meta.hostvars in JSON output (enforced in 2.23) |
| [M030](fixtures/M030/README.md) | Native | Conditional expressions that fail Jinja2 parsing will error in 2.23 instead of being silently ignored |
| [M031](fixtures/M031/README.md) | Native | Register sensitive-looking string values with register_secret for output masking (ansible-core 2.22+). |
| [M040](fixtures/M040/README.md) | Native | Python inventory plugin calls _compose() with the removed disable_lookups keyword. |
| [M047](fixtures/M047/README.md) | Native | Inventory plugin disable_lookups argument has no effect (removed in 2.23) |
| [M048](fixtures/M048/README.md) | Ansible | Prefer ansible.builtin when a non-builtin FQCN has a builtin equivalent. |
| [P001](fixtures/P001/README.md) | Ansible | Validate module name (Ansible required). |
| [P002](fixtures/P002/README.md) | Ansible | Validate module argument keys (Ansible required). |
| [P003](fixtures/P003/README.md) | Ansible | Validate module argument values (Ansible required). |
| [P004](fixtures/P004/README.md) | Ansible | Validate variables (Ansible required). |
| [R101](fixtures/R101/README.md) | Native | Task executes a parameterized command. |
| [R103](fixtures/R103/README.md) | Native | Task executes content downloaded by a preceding task. |
| [R104](fixtures/R104/README.md) | Native | Download from an unauthorized source. |
| [R105](fixtures/R105/README.md) | Native | Outbound transfer to a parameterized destination. |
| [R106](fixtures/R106/README.md) | Native | Inbound transfer from a parameterized source. |
| [R107](fixtures/R107/README.md) | Native | Package installation with an insecure option. |
| [R108](fixtures/R108/README.md) | Native | Task or play enables privilege escalation. |
| [R109](fixtures/R109/README.md) | Native | Key or configuration change uses a parameterized value. |
| [R111](fixtures/R111/README.md) | Native | Role import uses a parameterized role name. |
| [R112](fixtures/R112/README.md) | Native | Taskfile import uses a parameterized path. |
| [R113](fixtures/R113/README.md) | Native | Package installation uses a parameterized package name. |
| [R114](fixtures/R114/README.md) | Native | File operation uses a parameterized path or source. |
| [R115](fixtures/R115/README.md) | Native | File deletion uses a parameterized path. |
| [R117](fixtures/R117/README.md) | Native | Role is from Galaxy/external source. |
| [R118](fixtures/R118/README.md) | OPA | Task downloads from an external source (inbound transfer). |
| [R401](fixtures/R401/README.md) | Native | Report inbound transfer sources. |
| [R402](fixtures/R402/README.md) | Native | Report variables used at end of sequence. |
| [R404](fixtures/R404/README.md) | Native | Expose variable_set for the task. |
| [R501](fixtures/R501/README.md) | Native | Suggest collection/role dependency. |
| [SEC:*](fixtures/SEC/README.md) | Gitleaks | Secret/credential detection (delegated to Gitleaks binary). |
