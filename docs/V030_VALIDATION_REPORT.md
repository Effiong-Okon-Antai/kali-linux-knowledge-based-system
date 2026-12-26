# v0.3.0-rc1 — Community review audit and validation report

> Archived rc1 report. Corresponding Linux logs and CSV results are in [evidence/rc1-validation](../evidence/rc1-validation/README.md). The current candidate report is [RC2_VALIDATION_REPORT.md](RC2_VALIDATION_REPORT.md). The observations below belong to rc1.

**Prepared:** 26 December 2026  
**Researcher / project owner:** Effiong Okon Antai  
**Status:** Local release candidate; not pushed, published or approved by independent reviewers.

## Executive result

A systematic metadata and schema audit was completed on the uploaded 31-tool, 14-active-task project. Both source and inferred ontologies were updated. The original MSc dissertation, query templates, historical screenshots and previous public release remain intact. Original tool/task IRIs are preserved. Separate active category individuals and recommendation classes replace obsolete merged categories.

### Automated validation from this candidate

| Check | Actual result |
|---|---|
| Tool records audited | 31/31; proposed mappings recorded |
| Active task records audited | 14/14 |
| SHACL structural validation | Both graphs conform |
| Descriptions | 31/31 present |
| Skill levels and categories | 31/31 present |
| Automated unittest suite | 21/21 pass (5 existing, 14 quality checks, 2 UI smoke tests) |
| Original SPARQL query templates | 5/5 execute with expected candidate counts |
| Stored graph retrieval consistency | 56/56 scenarios (280 timed queries) |
| HermiT OWL consistency | Completed without reported inconsistency |
| Inferred tool-domain type assertions | 155/155 agree with HermiT (after superclass closure) |
| isFollowedBy / SuggestedToolChain | 4/4 each agree with HermiT |
| isRelatedTo | 6 directed assertions (3 symmetric pairs) agree with HermiT |
| Expert recommendation relevance | **Not validated; pending independent assessment** |
| Public deployment | **Not attempted; approval required** |

See validation/test_run.txt, shacl_report.txt, hermit_report.txt and evaluation_results/summary.json. Actual local warmed query mean: 16.027 ms; timings vary with machine and software. The historical v0.1.0 mean of 5.069 ms is not a comparable same-environment benchmark. Empty filtered combinations (22 of 42) are not inherently bugs. A 100% retrieval consistency result only checks stored graph retrieval, not factual/semantic relevance.

### Detailed review register

| Finding | Candidate action / disposition |
|---|---|
| Ettercap description and wrong Dradis command | Corrected network inspection description and identifier. |
| Autopsy missing description / misplaced literal | Corrected description, identifier and Digital Forensics category. |
| Burp Suite / ZAP category and task relevance | Reclassified Web Application Security Testing; mapped primarily to Scan Vulnerabilities. |
| Merged Exploitation Password category | Retired; Metasploit and Armitage classified Exploitation Frameworks, sqlmap Web Application Security Testing. |
| Merged Scanning Forensics category | Retired; Digital Forensics and Network Traffic Analysis separated. |
| Crack Pass Word / Cracking Pass Word | Shared Password Recovery and Auditing category; task display label Crack Password. |
| Inconsistent Dradis / MagicTree reporting categories | Shared Reporting and Collaboration. MagicTree flagged as historical. |
| SearchSploit category and level | Vulnerability Research and Exploit Lookup; Beginner for lookup only. |
| Netdiscover and Unicornscan skill levels | Beginner for supervised address discovery; Intermediate for port scanning, respectively. |
| Armitage experience tag | Retained Advanced with rationale (framework knowledge and specialist judgement). |
| MSFVenom level | Advanced retained; no mandatory attack chain added. |
| Missing next-tool links | Replaced previous broad/unsupported links with contextual non-execution follow-ups and separate related-tool associations. Four explicit follow-ups; absence not a defect in itself. |
| Exploit Vulneraability / Eploitation Web / Report Finding Tools | Corrected visible labels; legacy task identifiers preserved, category identifiers migrated. |
| Singular heading | Corrected 1 Matching Tool; tests cover zero, one and plural. |
| Binwalk: no description/category | Added Firmware Analysis classification and description; Intermediate candidate level. |
| OpenVAS: swapped description/command | Corrected description and identifier-only metadata. |
| Tcpdump: Recon mistakenly stored as risk | One valid Medium risk value; separate phase. |
| Inferred tool membership in UserLevel | Corrected class hierarchy: skill classes subclass Tool, not UserLevel. |
| Legacy command-substring SWRL rule | Replaced reliance on command text with explicit task/category logic. |
| SuggestedToolChain and isFollowedBy mismatch | One documented direction; SWRL derives SuggestedToolChain from isFollowedBy; consistent stored output. |

### Reasoning and structural checks

All 19 revised SWRL rules use a documented positive class/property-atom subset. The deterministic materialiser reads these rules and applies named subclass closures and symmetric relationships to a fixed point; unsupported atoms fail loudly. The resulting graph was independently checked with HermiT through Owlready2 0.50 and Java 21. HermiT completed without a reported inconsistency; all recorded named type and relationship assertions compared identically. The earlier Pellet attempts with Owlready2 0.51 and 0.50 could not initialise because a bundled Jena class required Java class version 69, while Java 21 supports up to 65. This was an environment compatibility failure, not evidence that the ontology passes or fails Pellet.

SHACL checks enforce closed-world completeness for the populated graph. OWL uses open-world semantics. Neither system certifies factual descriptions, real-world operation or expert appropriateness. The application queries materialised inferences rather than performing live SWRL reasoning. Reasoning is not tool execution.

### Preserved research and limits

- Original dissertation file is byte-identical to the upload. Historical screenshots, including the password-cracking, skill filtering, suggested tools, sequencing, reachability and SWRL/Drools screenshots, are retained with their historical context. They are not evidence of the candidate's fresh results.
- Original queries remain executable. Their result counts changed where classifications or reviewed links changed: 3 password-task rows, 11 Intermediate rows, 31 suggestion-class rows, 4 sequences and 4 reachability rows.
- The candidate includes new evaluation evidence in evaluation_results/; original CSV evaluation files referenced by the historical report were not supplied. They have not been fabricated or replaced with new measurements presented as historical.
- Primary documentation pages were located for 30 tool records (see tool_audit.csv); the MITMf legacy project reference and package availability still need confirmation. Current executable names/package availability and technical mappings require maintainer and independent practitioner review. The supplied command property now contains identifiers only, by design.
- Release scope preserves OWL/SWRL/SPARQL methodology, but changes internal category IDs, class rules and some mappings. The original MSc dissertation is not revised retrospectively. Downstream queries relying on retired category IRIs require migration.
- Skill, risk, and relationship classifications are editorial/provisional. The benchmark CSV lists expected candidate results for all 14 active tasks as a starting point for a blinded independent expert review; do not present it as independent ground truth.
- GitHub Actions workflow updated locally but not actually run on GitHub. UI smoke tests ran using Streamlit AppTest; no remote deployment or full browser test was performed.
- Both reviewer observations and the owner's additional audit notes are tracked. No claim that Jack posted the second draft, endorsed the changes, or performed a re-review.

## Release approval gate

1. Maintainer reads the candidate audit CSV and rationale; checks exact tool classification and package status.
2. Invite an independent practitioner to assess the proposed benchmark and contextual relationships against the original project scope; record their own results, not prefilled approval.
3. On a new Git branch, compare the candidate diff with main and preserve historical evidence. Do not overwrite existing public release or dissertation.
4. Run CI and preview a separate Streamlit deployment or local version; verify all task/level selections including empty results.
5. Publish v0.3.0 only when the maintainer approves and clearly disclose remaining limitations. Invite Jack to reassess Issue #2; close it only after agreed resolution.

Public issue: https://github.com/Effiong-Okon-Antai/kali-linux-knowledge-based-system/issues/2
