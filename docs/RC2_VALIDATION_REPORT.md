# Semantic Cybersecurity Assistant — v0.3.0-rc2 validation

**26 December 2026 | Researcher: Effiong Okon Antai | Nottingham Trent University MSc Cybersecurity research extension.**

Status: local candidate, not committed or published. This report describes the original RC2 Linux build checks, supplemented by the owner-reported Windows run and screenshot review of the original RC2 build. The acknowledgement-only review copy requires a fresh version-bound check run. Historical results are not presented as current for the revised fingerprint. Jack76xx's technical review comment on Issue #2 prompted the audit. The issue list showed wobin1 as the account that opened the issue. Neither Jack's re-review nor endorsement is claimed.

## Results

| Measurement | rc1 | rc2 (Linux build) |
|---|---:|---:|
| Tool/task records | 31 / 14 | 31 / 14 |
| Descriptions, skill and category populated | 31/31 each | 31/31 each |
| SHACL conformance | Both graphs | Both graphs |
| Automated tests | 21/21 | 29/29 |
| Retrieval consistency | 56/56 | 56/56 |
| Timed retrievals | 280 | 280 |
| Non-empty task/level combinations | 20/42 | 20/42 |
| Direct contextual sequence pairs | 4 | 8 |
| Reachable sequence pairs | 4 | 9 |
| Symmetric related-tool pairs | 3 | 8 |
| Tools with at least one related tool | 6 | 15 |

Current Linux build: Python 3.12.16, RDFLib 7.5.0, Streamlit 1.69.0. Mean warmed query time 18.910 ms; minimum 6.121 ms, maximum 142.230 ms. This is a **local query benchmark**, not live web latency. The owner's Windows rc1 run (4.824 ms mean) and historical v0.1.0 GitHub Actions run (5.069 ms mean) are not equivalent environments; no speedup claim is made. See the exact original Linux results under evidence/rc2-pre-attribution-validation. Current results will be generated in evaluation_results/ and validation/ when the check runner is rerun.

Independent HermiT cross-check (Java 21, Owlready2 0.50) completed without reported inconsistency: 155 named tool type assertions, 8 direct sequence assertions, 8 SuggestedToolChain assertions and 16 directed related-tool assertions each matched stored inference with zero differences. This is a reasoner comparison, not independent practitioner validation.

## Additional work and scope decisions

- All rc1 corrected descriptions, categories, skill levels and task mappings were retained; the 19 positive SWRL rules were unchanged. The source graph was extended and the inferred graph regenerated.
- Four sequential records were added only for reporting completed authorised findings: Volatility, Nikto, Binwalk and Wireshark may each link to Dradis. These are contextual documentation suggestions, not tool integration or execution steps.
- Five related-tool associations were added, including forensic complementary capabilities and historical interface/component associations. The register contains a rationale for every direct or related pair. Sequential offensive chains suggested during review were not adopted; no link is mandatory. 23 tools still have no recorded next step, which is not inherently an error.
- rc1 already had a written skill rubric; rc2 makes it visible, with per-tool provisional rationale. Armitage remains Advanced because interpreting results and understanding the framework require specialist judgement. A GUI is not evidence of beginner suitability.
- Dashboard now loads generated JSON and checks release, asserted and inferred graph hashes and a fingerprint of experimental inputs/code/tests before display. Missing or stale results are labelled unavailable. Historical baseline remains unchanged and separate. The included build report must not be described as an owner Windows run.
- CSV export retains previous columns and adds skill rationale, maintenance status and relationship rationales. Added structured feedback template (available on GitHub only after publication).
- Runtime architecture diagram now explicitly distinguishes offline materialisation from read-only SPARQL retrieval. The Tool Finder summary is compacted for mobile. The rc2 application views and current dashboard data passed Streamlit AppTest. A separate real Chromium browser check could not start because the environment lacked a working Chromium binary; owner browser/mobile testing remains pending. rc1 emulation was owner-tested, not a substitute for rc2 physical-device testing. GitHub link destinations encoded in the app were checked by automated tests; actual click-through and issue submission were not performed.

## Maintenance source review (26 December 2026)

| Record | Finding | Reference |
|---|---|---|
| MITMf | Upstream explicitly discontinued and archived in 2018; historical research record only, not recommended for current use. | https://github.com/byt3bl33d3r/MITMf |
| MagicTree | Vendor lists v1.3; ongoing maintenance and compatibility not established. Historical warning retained. | https://www.gremwell.com/download |
| Armitage | Kali lists version 20221206; distribution catalogue does not establish current upstream maintenance. Compatibility caution added. | https://www.kali.org/tools/armitage/ |
| Unicornscan | Kali catalogue and 2026 upgrade request indicate checking actual package version is necessary; installed version not verified. | https://www.kali.org/tools/unicornscan/ ; https://bugs.kali.org/view.php?id=9505 |

The remaining 27 tool records retain rc1 reference links but current maintenance, license, package compatibility and security status have not been assessed. No tools were installed or executed. Maintenance findings and scope are documented in validation/tool_audit.csv; they are not expert approval.

## Issue #2 disposition

rc1 audit report and audit register retain individual original finding dispositions; rc2 preserves those corrections. The owner visually inspected all 31 records across 14 tasks, sample filter combinations, CSV export, dashboard and research pages on rc1; current candidate must be retested. Suggested relationship extensions were reviewed with a contextual non-execution policy, not filled just to raise a metric. The original dissertation and original historical screenshots are retained byte-for-byte. Prior baseline category IRIs retired in rc1 still require downstream query migration. Historical source reports represent earlier revisions.

## Reproduction and release gate

1. Extract separately, install requirements, run `python validation/run_checks.py`, and inspect terminal and dashboard. It will generate evidence for the actual run environment.
2. Run `python -m streamlit run app.py` and retest cards, filters, CSV, dashboard, feedback and mobile layout. Stop rc1 first if necessary. Verify feedback and resource links without filing dummy issues.
3. Practitioner review of all proposed skill levels, relationships, descriptions, benchmark relevance and legacy record handling remains outstanding. Invite Jack to review a separate candidate when the maintainer authorises publishing.
4. Compare against public main on a dedicated branch, preserve historical evidence, review the diff and run GitHub Actions. CI workflow is prepared but has not run against rc2 on GitHub. Release only after maintainer approval.

A 100% retrieval consistency figure means the engine retrieves the expected sets in the stored graph; it does not establish factual accuracy, completeness or independent recommendation quality.

## Owner local review and acknowledgement-only revision (26 December 2026)

The maintainer provided screenshots and a JSON export for the original RC2 Windows build: 29/29 automated tests, SHACL pass for both graphs, 56/56 consistent retrieval cases, 280 timed queries, 20/42 non-empty filtered combinations, mean warmed local query time 4.817 ms (Python 3.12.10, RDFLib 7.5.0). The supplied JSON matched the displayed evaluation. A sample Volatility CSV export contained one record and all 12 columns. Screenshots showed the selected desktop cards, methodology and evaluation pages, and selected cards and expanded sidebar in Edge iPhone 16 emulation (393 x 852 CSS pixels), and both feedback links led to the expected GitHub issue pages. These observations do not establish physical-device compatibility, complete accessibility, independent recommendation accuracy, or a completed practitioner reassessment. Other resource links were not all manually verified.

Issue #2 screenshot showed Jack76xx authored the technical feedback comment, rather than opened the issue. The review copy adjusts only the application acknowledgement text and associated documentation. Source and inferred ontology, engine, rules, queries, dependencies and test files are byte-identical to the original RC2 build. Earlier evaluation results have been archived because the app change alters the candidate fingerprint. Run the full check runner again before claiming current validation. The local review copy has not been published.

Known observation: Edge DevTools showed an aria-hidden/focused-descendant warning involving the app header during mobile emulation. No visible functional failure was observed in the supplied screenshots; origin and assistive-technology impact are not yet established. Reproduce with keyboard navigation, focus management and screen-reader checks in a future accessibility review. Do not claim WCAG compliance.

Keep the original Windows JSON, CSV and screenshots separately as evidence of the original RC2 build. This package does not include the user's Windows captures or exports. Keep Issue #2 open pending the reviewer's response and maintainer decision.
