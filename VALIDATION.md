# APME validation run

APME revision: `b899ae55f6f7d955e239439f70ce366eab63e308` (Engine reported 0.2.10). The local daemon used OPA 1.23.3. The isolated baseline requested ansible-core 2.20. A second daemon environment using Python 3.13 assessed M023 and M031 with ansible-core 2.22. R404 was explicitly enabled in a separate run.

## Coverage and results

| Check | Result |
| --- | --- |
| Fixture integrity | 167 rule branches match their combined subtrees. 526 annotated cases include 265 hit expectations and 261 clean expectations. The combined entrypoint imports 162 conventional playbooks. |
| Isolated baseline | All 167 projects returned an assessment, with 590 findings across all rule IDs, including incidental findings. |
| Combined catalog project | The assessment returned 509 findings. It reported incomplete runtime syntax coverage under L057 because the snapshot includes project plugins and collections. |
| Deployment interaction project | The assessment returned 22 findings. L007 and L013 both attached to the unnecessary shell task. R115 attached to variable deletion. The corresponding fixed command and fixed deletion had no matching finding. |
| Rules with unavailable implementations or services | Eleven expectations are for the five entries marked unimplemented. Three SEC expectations require a Gitleaks-enabled deployment. The local daemon did not run Gitleaks. |
| Version-specific assessment | On core 2.22, M031 reported both unmasked assignments and none of the three controls. No M023 finding was returned for its deprecated lookup-string cases. Core 2.23 and 2.24 cases were not validated on those target runtimes. |

## Examples to investigate

| Rule | Observed assessment | Interpretation |
| --- | --- | --- |
| [L007](fixtures/L007/README.md) | Flagged the simple shell task. The quoted literal pipe case and both controls had no L007 finding. | Candidate miss. The quoted pipe is data and does not require a shell. |
| [L058](fixtures/L058/README.md) | Flagged both invalid module argument cases. The two valid counterparts had no L058 finding. | Positive and clean locations agree with intent on this baseline. |
| [M015](fixtures/M015/README.md) | Flagged the two genuine variable references and the plain debug string `play_hosts`. | Candidate false positive on a label that does not read the variable. |
| [R103](fixtures/R103/README.md) | Flagged execution of the templated download destination and execution of the similarly named `.bak` path. No R103 was returned for the download with a fixed URL. | Candidate false positive on the different path. The fixed URL case is also a candidate miss under the catalog's broad intent. |
| [L060](fixtures/L060/README.md) | Attached the length finding to the surrounding debug task, whose source context includes all four comment line lengths. | Source attribution is ambiguous. The report alone cannot tell whether the 159 and 160 character controls were flagged. |

The location triage script matched 162 hit cases and found no matching rule at 240 clean locations. It identified 93 candidate misses, 10 candidate false positives, and 7 ambiguous locations. Treat these as review queues, since the baseline includes version-dependent cases, checks that require external context, and formatting that happens before assessment. A lack of a matching finding does not establish that a validator evaluated an input. Consult each rule's setup and the returned validator diagnostics before filing defects.

These assessments were captured before approval of any fixes. The playbooks were not executed.
