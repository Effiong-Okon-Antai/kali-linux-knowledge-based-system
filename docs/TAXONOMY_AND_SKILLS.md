# Candidate taxonomy, skills and relationship policy

## Taxonomy
Tool, Task, Category and UserLevel are distinct semantic concepts. A primary category is a capability grouping rather than a synonym for a task. The 14 active controlled categories are Wireless Security Assessment, Wireless Monitoring, Exploitation Frameworks, Digital Forensics, Firmware Analysis, Web Application Security Testing, Reporting and Collaboration, Network Traffic Analysis, Network Interception Assessment, Password Recovery and Auditing, Vulnerability Assessment, Payload Generation, Network Discovery and Scanning, and Vulnerability Research and Exploit Lookup.

The candidate uses Category individual IDs beginning with Cat and separately typed recommendation classes beginning with Rec; each Rec class subclasses SuggestedTool, which subclasses Tool. Category-specific SWRL rules map category assertions to recommendation memberships. Legacy tool and task IRIs (even if their historical spelling contains errors) remain unchanged to preserve original query compatibility; human-facing rdfs:label values are corrected. Older category/class IRIs have been retired from the current taxonomy, so downstream queries on those original categories must migrate.

One primary category is currently populated for each tool. The graph can support multiple categories when explicitly justified. Hashcat and John the Ripper are offline recovery/auditing tools; Hydra addresses online authentication auditing. The common category does not mean identical capabilities.

## Skill-level assessment
The levels denote the knowledge generally required for a constrained, authorised educational use, not certification, safe independent operation, or maximum capability.

| Level | Criteria |
|---|---|
| Beginner | Basic guided use, modest setup and basic interpretation; explicit scope remains required. |
| Intermediate | Networking/OS or security knowledge, meaningful configuration and interpretation. |
| Advanced | Specialist prerequisites, complex configuration, nuanced security judgement, or potentially consequential use. |

Check class inference independently: BeginnerTool, Intermediate Tool (legacy ID IntermidiateTool), AdvancedTool subclass Tool, not UserLevel. Actual experience is a separate individual property.

Risk is independent of skill. Low/Medium/High are legacy indicative qualitative labels, not measured probabilities or a validated risk score. User, target, consent, environment, data handling and configuration can change risk. Invalid risk/phase field values were corrected; full context-specific risk assessment and review remain pending. Existing legal notes are historical cautions, not legal advice.

## Optional semantic relationships
Sequences are recorded only where a contextual follow-up is plausible, with a rationale in the relationship review CSV. They are not operational directions, integrations, or mandatory stages. Related tools indicate functional association, not order. No link is inferred merely because two tools share a category. Missing links are not automatically defects. A legacy asserted chain with inconsistent direction or rationale is removed unless supported. Do not create offensive workflow sequences merely to raise relationship coverage.

## Reference policy
The rc1 audit contains documentation references for the records. In rc2, maintenance checks for MITMf, MagicTree, Armitage and Unicornscan are explicitly distinguished from the open review of the other 27 records. See the maintenance fields of tool_audit.csv and the current validation report. Source descriptions are editorial summaries; levels, mappings and illustrative relationships are provisional maintainer decisions. Check maintenance, package version, licensing and semantics before final publication. Dedicated practitioner validation is pending for all records.

## rc2 release decisions

The rubric was already defined in rc1; rc2 exposes the existing per-tool rationale on cards and in CSV export. No skill levels changed without further practitioner input. Armitage stays Advanced provisionally; GUI access alone does not remove framework or security judgement prerequisites. Historical records remain searchable for research continuity with explicit cautions. The benchmark remains a provisional worksheet, not expert ground truth.
