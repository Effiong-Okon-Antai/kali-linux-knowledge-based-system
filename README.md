# Semantic Cybersecurity Assistant (SCA)

## v0.3.0-rc2 — Semantic relationship and reproducibility improvements

**Review candidate — not yet published or independently validated.**

A web-based extension of Effiong Okon Antai's 2025 MSc Cybersecurity research at Nottingham Trent University: *A Semantically Developed Knowledge-Based System for Deploying Kali Linux Tools*. The original dissertation and historical screenshots remain unchanged.

The project uses OWL, SWRL, stored reasoning output, RDFLib and SPARQL. This application provides educational decision support for authorised activities only; it does not execute tools. The public Streamlit app remains the existing release until the maintainer approves and deploys this candidate. [Existing deployed release](https://semantic-cybersecurity-assistant.streamlit.app/).

### What changed in rc2
- Preserved 31 tools, 14 tasks, the existing three-level rubric and all rc1 classification corrections. Added card-level skill rationale and source-backed maintenance caveats.
- Added four contextual non-execution reporting follow-ups and five non-sequential functional associations. Eight source tools now have sequential links; eight symmetric related-tool pairs cover 15 tools. No operational attack workflow is recommended.
- Added version- and input-fingerprint-bound evaluation and validation results, a historical comparison, a clearer offline/runtime architecture and a structured feedback template.
- Shortened the mobile summary; the owner supplied selected desktop and mobile-emulation screenshots for the original rc2 build. Physical-device and accessibility testing remain outstanding.
- Review-copy revision: clarified that Jack76xx authored the review comment on Issue #2; archived the original RC2 Linux results. Rerun validation for the updated app fingerprint before using the current dashboard.
- Preserved rc1 evaluation and validation logs under evidence/rc1-validation.

### What changed in rc1
- Audited 31 tool records and 14 active tasks; corrected missing and misplaced descriptions, inconsistent categories, display labels and skill tags.
- Introduced 14 controlled categories with separate recommendation classes; retained legacy tool/task IRIs for compatibility.
- Recommendation retrieval explicitly requires inferred SuggestedTool membership.
- Rebuilt inferred ontology using a reproducible positive SWRL subset and independently compared named assertions with HermiT.
- Added SHACL constraints, documented skill criteria, contextual optional tool relationships and regression/UI tests.
- Preserved historical query examples and evidence; candidate results are recorded separately.
- Credit: Jack76xx's constructive external review on [Issue #2](https://github.com/Effiong-Okon-Antai/kali-linux-knowledge-based-system/issues/2) informed these improvements. Subsequent owner-supplied findings were incorporated but not attributed as independently posted feedback.

### Install and test
Python 3.11 or 3.12 recommended.

    python -m pip install -r requirements.txt
    python validation/run_checks.py
    python -m streamlit run app.py

The check runner performs SHACL validation, tests and retrieval evaluation and writes matching results for the dashboard. The archived original RC2 build results are Linux measurements, not measurements from your device. This acknowledgement-only revision requires a fresh run; current reports appear after the check runner succeeds. Rerun locally before capturing evidence. Individual scripts remain available; running the evaluation alone does not certify tests.

Rebuild stored inference output:

    python validation/regenerate_inferred.py
    python validation/run_checks.py

For an independent OWL reasoning cross-check, Java and optional dependencies are required:

    python -m pip install -r requirements-reasoner.txt
    python validation/check_hermit.py

An automated pass is not independent expert validation. The benchmark is a provisional human-review worksheet. Historical tools require availability checks before use.

### Review materials
- [Change log](CHANGELOG.md)
- [Current candidate validation report](docs/RC2_VALIDATION_REPORT.md)
- [Archived rc1 audit report](docs/V030_VALIDATION_REPORT.md)
- [Current release architecture](docs/RC2_ARCHITECTURE.md)
- [Release validation summary](validation/check_results.json)
- [Taxonomy and skill framework](docs/TAXONOMY_AND_SKILLS.md)
- [Tool audit (31 records)](validation/tool_audit.csv)
- [Task audit (14 records)](validation/task_audit.csv)
- [Relationship review](validation/relationship_review.csv)
- [Provisional benchmark](benchmarks/expected_recommendations.csv)
- [New evaluation results](evaluation_results/summary.json)
- [Historical technical report](docs/TECHNICAL_EVALUATION_REPORT.md)
- [Historical evidence](evidence/README.md)
