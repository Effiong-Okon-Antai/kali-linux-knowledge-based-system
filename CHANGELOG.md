# Changelog

## 0.3.0-rc2 — 26 December 2026 (local review candidate)

- Retained rc1 class, task and skill mappings, with per-tool skill rationale and source-specific maintenance cautions.
- Extended contextual reporting relationships (eight direct, nine reachable pairs); eight symmetric functional association pairs. All are provisional. No offensive sequential chains added.
- Generated release dashboard results from version- and fingerprint-bound validation and evaluation files; historical v0.1.0 figures remain unchanged.
- Added an offline inference/runtime architecture explanation, review credit, structured issue template and compact tool/task summary.
- Regenerated stored inferences, repeated SHACL, regression tests, SPARQL evaluation and HermiT verification. Preserved rc1 validation records separately.
- Original rc2 Windows/browser review and feedback link checks supplied by the owner; see the validation report for scope and results.
- Review-copy revision: corrected review-comment attribution; documented the observed mobile aria-hidden/focus warning; archived original Linux results and require a fresh run for the changed fingerprint. No ontology or recommendation logic change.
- Remaining: refreshed validation for the review copy, physical-device/accessibility checks, practitioner review, approved branch/PR and GitHub CI/deployment.

## 0.3.0-rc1 — 26 December 2026 (local review candidate)

### Fixed
- Corrected descriptions and identifier metadata for Ettercap, Autopsy, Binwalk and OpenVAS; corrected Tcpdump's displaced phase/risk datum.
- Corrected task labels and canonical tool display names.
- Consolidated password-auditing and reporting categories; separated exploitation, network scanning/traffic analysis, firmware and digital forensics.
- Corrected recommendation headings for singular/plural and made empty state explicit.

### Changed
- Reassessed skill tags with a documented rubric. Netdiscover and SearchSploit become Beginner (limited task context); Unicornscan becomes Intermediate. Armitage remains Advanced with rationale.
- Burp Suite and ZAP now map primarily to vulnerability assessment; Unicornscan maps to port scanning. All 31 tool IDs and 14 active task IDs remain.
- Category individuals and recommendation classes now have distinct identifiers; skill-class hierarchy applies to Tool, not UserLevel. Revised SWRL rules derive recommendations and documented relationships; removed command-substring inference.
- Recommendation queries now require materialised SuggestedTool membership as well as task and optional skill matching.
- Reviewed legacy sequencing and replaced unsupported or misleading links with a small set of contextual non-execution follow-ups. Related tools are separate and never assumed mandatory. Legacy tool records are labelled.
- Supplied hasCommand values now store identifier-only metadata, not operational command examples. Original historical material remains unchanged.

### Added
- SHACL shapes, deterministic positive SWRL materialisation, independent HermiT verification script, validation records, provisional benchmark, audit CSVs, regression tests and Streamlit smoke tests.
- CI candidate checks run SHACL, tests and evaluation.

### Acknowledgements
Thanks to Jack76xx for the external technical review in Issue #2. Owner-supplied follow-up audit observations have also been considered. No claim of Jack's approval, endorsement or reassessment is made.

### Pending before v0.3.0 final
Maintainer review of changed ontology mappings, review of tool availability/versions, independent practitioner benchmark, and deployment smoke test. Pellet could not start because of Java compatibility; HermiT succeeded instead.

## 0.2.0 and earlier
Existing public releases and historical evidence are unchanged.
