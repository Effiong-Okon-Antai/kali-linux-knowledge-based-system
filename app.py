
import csv
import io
from pathlib import Path
import streamlit as st
from release_info import VERSION, ROOT, INFERRED, sha256, provenance, read_verified_result

from ontology_engine import (
    K, load_graph, label, choices, recommend, next_tools, related_tools, match_heading
)

st.set_page_config(
    page_title="Semantic Cybersecurity Assistant",
    page_icon="🛡️",
    layout="wide"
)

REPO = (
    "https://github.com/Effiong-Okon-Antai/"
    "kali-linux-knowledge-based-system"
)

@st.cache_resource
def graph(inferred_hash):
    return load_graph()

g = graph(sha256(INFERRED))

def readable(node):
    return label(g, node)

def display_nodes(nodes):
    return ", ".join(readable(node) for node in nodes) or "None recorded"

@st.cache_data
def relationship_notes():
    path = Path(__file__).resolve().parent / "validation/relationship_review.csv"
    with path.open(encoding="utf-8", newline="") as handle:
        notes = {}
        for r in csv.DictReader(handle):
            a, b, relation = r["source"], r["target"], r["relationship"]
            notes[(a,b,relation)] = r["rationale"]
            if relation == "isRelatedTo":
                notes[(b,a,relation)] = r["rationale"]
        return notes

@st.cache_data
def tool_audit():
    with (ROOT / "validation/tool_audit.csv").open(encoding="utf-8", newline="") as handle:
        return {r["tool_id"]:r for r in csv.DictReader(handle)}

def identifier(node):
    return str(node).rsplit("#", 1)[-1]

def values(tool, predicate):
    items = sorted({
        readable(n) for n in g.objects(tool, predicate)
    })
    return ", ".join(items) or "None recorded"

tasks = choices(g, K.isUsedFor)
levels = choices(g, K.requiresSkillLevel)
tools = set(g.subjects(K.isUsedFor, None))

# Sidebar
with st.sidebar:
    st.title("🛡️ SCA")
    st.caption("Semantic Cybersecurity Assistant")
    st.caption(f"Version {VERSION} · review candidate")

    st.divider()

    page = st.radio(
        "Navigation",
        [
            "Tool Finder",
            "Technical Evaluation",
            "Research & Methodology",
            "Feedback"
        ]
    )

    st.divider()
    st.markdown("### Project Resources")
    st.markdown(f"[GitHub Repository]({REPO})")
    st.markdown(f"[Software Releases]({REPO}/releases)")
    st.markdown(
        f"[Technical Report]({REPO}/blob/main/"
        "docs/TECHNICAL_EVALUATION_REPORT.md)"
    )

    st.divider()
    st.caption("Developed by Effiong Okon Antai")
    st.caption("MSc Cybersecurity | NTU")

# Main header
st.title("Semantic Cybersecurity Assistant")

st.caption(
    "Ontology-driven cybersecurity knowledge "
    "and decision support"
)

st.info(
    "Educational decision support for authorised "
    "security activities only. This application "
    "does not execute cybersecurity tools."
)

# TOOL FINDER
if page == "Tool Finder":

    st.header("Cybersecurity Tool Finder")

    st.write(
        "Select a cybersecurity task and experience "
        "level to explore tools recorded in the "
        "semantic knowledge base."
    )

    st.markdown(f"**{len(tools)}** tools · **{len(tasks)}** tasks · **{len(levels)}** experience levels")

    st.divider()

    left, right = st.columns(2)

    with left:
        task = st.selectbox(
            "Select Cybersecurity Task",
            tasks,
            format_func=readable
        )

    with right:
        level = st.selectbox(
            "Select Experience Level",
            [None] + list(levels),
            format_func=lambda n: (
                "All Experience Levels"
                if n is None else readable(n)
            )
        )

    results = recommend(g, task, level)

    st.subheader(match_heading(len(results)))

    if not results:
        st.warning(
            "No matching relationship is recorded "
            "for this selection. Try another "
            "experience level or select all levels."
        )

    rows = []

    for tool in results:

        description = str(
            g.value(tool, K.hasDescription)
            or "No description recorded."
        )

        skill = values(tool, K.requiresSkillLevel)
        category = values(tool, K.belongsToCategory)
        next_nodes = next_tools(g, tool)
        next_tool = display_nodes(next_nodes)
        related_nodes = related_tools(g, tool)
        related_tool = display_nodes(related_nodes)
        audit = tool_audit().get(identifier(tool), {})
        skill_rationale = audit.get("skill_rationale", "Rationale pending.")
        maintenance = audit.get("maintenance_status", "Current maintenance not assessed")
        maintenance_note = audit.get("maintenance_note", "")

        with st.container(border=True):

            st.subheader(readable(tool))
            st.write(description)
            st.caption("Match: recorded task and experience level, with an inferred SuggestedTool classification.")

            col1, col2 = st.columns(2)

            with col1:
                st.markdown("**Experience Level**")
                st.write(skill)
                st.caption(f"Provisional: {skill_rationale}")

            with col2:
                st.markdown("**Tool Category**")
                st.write(category)

            st.markdown("**Recorded Next-Tool Relationships**")
            st.write(next_tool)
            for node in next_nodes:
                rationale = relationship_notes().get((identifier(tool),identifier(node),"isFollowedBy"))
                if rationale:
                    st.caption(f"{readable(node)}: {rationale}")
            st.markdown("**Related tools (not a sequence)**")
            st.write(related_tool)
            for node in related_nodes:
                rationale = relationship_notes().get((identifier(tool), identifier(node), "isRelatedTo"))
                if rationale:
                    st.caption(f"{readable(node)}: {rationale}")
            if identifier(tool) in {"MITMf", "MagicTree", "Armitage", "Unicornscan"}:
                st.warning(f"{maintenance}. {maintenance_note}")
            else:
                st.caption("Current package maintenance and compatibility have not been independently verified.")
            st.caption(
                "Scope: authorised research only. "
                + str(g.value(tool, K.hasEthicalNote) or "")
            )
            st.caption(
                "Ontology-recorded relationships, "
                "not independently validated optimal workflows."
            )

        rows.append({
            "Tool": readable(tool),
            "Task": readable(task),
            "Selected Experience Level": (
                "All levels" if level is None
                else readable(level)
            ),
            "Description": description,
            "Recorded Skill Level": skill,
            "Category": category,
            "Next Tool": next_tool,
            "Related Tools": related_tool,
            "Skill Rationale": skill_rationale,
            "Maintenance Status": maintenance,
            "Next Tool Rationale": "; ".join(relationship_notes().get((identifier(tool),identifier(n),"isFollowedBy"),"") for n in next_nodes),
            "Related Tool Rationale": "; ".join(relationship_notes().get((identifier(tool),identifier(n),"isRelatedTo"),"") for n in related_nodes)
        })

    if rows:
        output = io.StringIO()
        writer = csv.DictWriter(
            output,
            fieldnames=list(rows[0].keys())
        )
        writer.writeheader()
        writer.writerows(rows)

        st.download_button(
            "Download Recommendations (CSV)",
            data=output.getvalue(),
            file_name="cybersecurity_recommendations.csv",
            mime="text/csv"
        )

# TECHNICAL EVALUATION
elif page == "Technical Evaluation":

    st.header("Technical Evaluation Dashboard")
    st.subheader("Current candidate metadata coverage")
    current_coverage = {
        "Tools with descriptions": sum(bool(g.value(t, K.hasDescription)) for t in tools),
        "Tools with skill classifications": sum(bool(g.value(t, K.requiresSkillLevel)) for t in tools),
        "Tools with categories": sum(bool(g.value(t, K.belongsToCategory)) for t in tools),
        "Tools with next-tool relationships": sum(bool(next_tools(g,t)) for t in tools),
        "Tools with related tools": sum(bool(related_tools(g,t)) for t in tools),
    }
    st.table({"Attribute": list(current_coverage), "Recorded": [
        f"{v} / {len(tools)}" for v in current_coverage.values()]})
    st.caption("Coverage measures recorded information, not independent technical correctness. Next-tool links are optional.")
    st.subheader("Current release evaluation")
    expected = provenance()
    evaluation = read_verified_result(ROOT / "evaluation_results/summary.json", expected)
    checks = read_verified_result(ROOT / "validation/check_results.json", expected)
    required = {"total_query_cases", "consistent_cases", "mean_query_ms", "min_query_ms",
                "max_query_ms", "repeats_per_case", "filtered_combinations", "empty_filtered_cases",
                "generated_at", "python", "rdflib", "platform", "ontology_sha256"}
    if evaluation and required.issubset(evaluation):
        q = evaluation["total_query_cases"]
        a,b,c = st.columns(3)
        a.metric("Consistent cases", f"{evaluation['consistent_cases']} / {q}")
        b.metric("Mean local query time", f"{evaluation['mean_query_ms']} ms")
        c.metric("Timed executions", q * evaluation["repeats_per_case"])
        st.caption(f"Generated {evaluation['generated_at']} | Python {evaluation['python']} | RDFLib {evaluation['rdflib']} | {evaluation['platform']}")
        st.caption(f"Inferred ontology SHA-256: {evaluation['ontology_sha256']}")
        st.write(f"Non-empty filtered combinations: {evaluation['filtered_combinations']-evaluation['empty_filtered_cases']} / {evaluation['filtered_combinations']}")
        st.caption("Warmed local SPARQL retrieval timings; not web latency or independent recommendation accuracy. Different environments cannot establish a speedup.")
        st.download_button("Download current evaluation (JSON)", data=(ROOT/"evaluation_results/summary.json").read_text(encoding="utf-8"),file_name="summary.json",mime="application/json")
    else:
        st.info("No current, matching evaluation report. Run python evaluate_engine.py and reload this page.")
    if checks and {"shacl_passed","tests_passed","tests_run","all_passed","generated_at"}.issubset(checks):
        st.write("SHACL (both graphs): " + ("PASS" if checks["shacl_passed"] else "FAIL"))
        st.write(f"Automated tests: {checks['tests_passed']} / {checks['tests_run']} passed")
        st.caption(f"Recorded validation run {checks['generated_at']}. Results match current candidate files.")
        if not checks["all_passed"]:
            st.warning("One or more release checks did not pass. Check the validation reports.")
    else:
        st.info("No current, matching automated validation summary. Run python validation/run_checks.py to generate it.")

    st.subheader("Coverage comparison")
    names = ["Descriptions", "Skill classifications", "Category classifications", "Next-tool relationships", "Related-tool coverage"]
    st.table({"Attribute":names,"Historical v0.1.0":["29 / 31","31 / 31","30 / 31","6 / 31","Not recorded"],
              "Current candidate":[f"{v} / {len(tools)}" for v in current_coverage.values()]})
    st.caption("Sequential links are optional contextual records, not a coverage quota. Old links were pruned; rc2 adds documented reporting follow-ups and separate functional associations.")

    st.subheader("Historical baseline (unchanged)")

    st.caption(
        "Historical baseline: version 0.1.0 | "
        "8 December 2026 | GitHub Actions"
    )

    a, b, c = st.columns(3)

    a.metric("Retrieval Consistency", "100%")
    b.metric("Consistent Scenarios", "56 / 56")
    c.metric("Mean Query Time", "5.069 ms")

    d, e, f = st.columns(3)

    d.metric("Evaluated Tools", 31)
    e.metric("Evaluated Tasks", 14)
    f.metric("Timed Executions", 280)

    st.divider()

    st.subheader("Historical query performance")

    st.table({
        "Metric": [
            "Minimum",
            "Mean",
            "Maximum"
        ],
        "Execution Time (ms)": [
            4.698,
            5.069,
            15.982
        ]
    })

    st.subheader("Historical ontology coverage")

    st.write("Task and experience-level combinations")

    st.progress(18 / 42)
    st.write("18 of 42 combinations returned matching tools.")

    st.table({
        "Knowledge Attribute": [
            "Tools with descriptions",
            "Tools with skill classifications",
            "Tools with category classifications",
            "Tools with next-tool relationships"
        ],
        "Recorded Coverage": [
            "29 / 31",
            "31 / 31",
            "30 / 31",
            "6 / 31"
        ]
    })

    st.warning(
        "100% retrieval consistency does not mean "
        "100% recommendation accuracy. Independent "
        "validation remains outstanding."
    )

    st.caption(
        "These are historical benchmark results, "
        f"not live performance measurements of version {VERSION}."
    )

    st.markdown(
        f"[View Historical Supporting Evaluation Files]"
        f"({REPO}/tree/main/evidence/evaluation)"
    )

    st.markdown(
        f"[View Historical Automated Evaluation Run]"
        f"({REPO}/actions/runs/48081678093)"
    )

# RESEARCH AND METHODOLOGY
elif page == "Research & Methodology":

    st.header("Research & Methodology")

    st.subheader("Academic Research Foundation")

    st.write(
        "This application extends my MSc Cybersecurity "
        "research undertaken at Nottingham Trent "
        "University in 2025."
    )

    st.markdown(
        "**Original research title:** "
        "A Semantically Developed Knowledge-Based "
        "System for Deploying Kali Linux Tools."
    )

    st.markdown("**Researcher:** Effiong Okon Antai")

    st.subheader("Research Technologies")

    st.markdown("""
- Web Ontology Language (OWL)
- Semantic Web Rule Language (SWRL)
- SPARQL
- RDFLib
- Python
- Streamlit
- SHACL structural validation (pySHACL)
- Offline positive SWRL subset materialisation and HermiT cross-check
- Automated testing and GitHub Actions
    """)

    st.subheader("System Architecture")

    st.markdown("**Offline knowledge preparation**")
    with st.container(border=True):
        st.markdown("**Asserted OWL knowledge base**")
        st.caption("Tools, tasks, categories, skill levels and curated relations.")
        st.markdown("↓ Positive SWRL rules + subclass/symmetry closure")
        st.markdown("**Materialised inferred OWL graph**")
        st.caption("SHACL checks for both graphs; optional HermiT cross-check for named domain assertions.")
    st.markdown("**Runtime decision support**")
    with st.container(border=True):
        st.markdown("**Streamlit interface**")
        st.markdown("↕ Python recommendation engine")
        st.markdown("↕ SPARQL / RDFLib")
        st.markdown("↕ Stored inferred OWL graph")
        st.caption("Read-only retrieval; no live rule execution and no tool execution.")
    st.subheader("Experience level framework (provisional)")
    st.markdown("""
- **Beginner:** guided basic use, modest setup and basic interpretation.
- **Intermediate:** domain knowledge, meaningful configuration and interpretation.
- **Advanced:** specialist prerequisites or consequential judgement.
""")
    st.caption("The level describes constrained educational use, not certification or a validated risk rating. Each card includes a rationale.")
    st.subheader("Validation and review")
    st.write("SHACL checks data completeness and constraints. Rule regeneration is compared to the stored graph; HermiT is an optional independent reasoner cross-check. SPARQL regression tests check retrieval against stored assertions. Practitioner review of relevance, experience levels and relationships is still pending.")
    st.markdown(f"Jack76xx's technical review on [Issue #2]({REPO}/issues/2) informed the audit. This is acknowledgement of feedback, not approval or endorsement.")

    st.subheader("Development Timeline")

    st.markdown("""
- **2025:** Original MSc cybersecurity research.
- **October 2026:** Additional ontology validation.
- **December 2026:** AI-assisted web application extension.
- **December 2026:** Version 0.1.0 and automated evaluation.
- **Version 0.2.0:** Enhanced interface and research dashboard.
- **Version 0.3.0-rc1:** Knowledge base audit and structural validation; owner conducted local Windows tests and interface review.
- **Version 0.3.0-rc2:** Contextual relationship review, provenance-bound evaluation, improved methodology and review workflow; independent practitioner review pending.
    """)

    st.subheader("Potential Applications")

    st.markdown("""
- Cybersecurity education and training.
- University cybersecurity laboratories.
- Ethical hacking education.
- Cybersecurity knowledge management.
- Professional development.
- Semantic cybersecurity research.
    """)

    st.subheader("Research Limitations")

    st.write(
        "The application queries stored ontology "
        "relationships and inferences. It does not "
        "perform live SWRL reasoning or execute "
        "cybersecurity tools."
    )

    st.write(
        "Independent recommendation validation, "
        "scalability testing and practitioner "
        "evaluation remain future research activities."
    )

# FEEDBACK
elif page == "Feedback":

    st.header("Research Feedback")

    st.write(
        "Cybersecurity professionals, researchers, "
        "educators and students are invited to "
        "evaluate this research prototype."
    )

    st.subheader("Areas for Feedback")

    st.markdown("""
- Relevance of recommended tools.
- Appropriateness of experience classifications.
- Completeness of cybersecurity task coverage.
- Accuracy of tool descriptions.
- Suitability of tool sequencing relationships.
- Application usability.
- Suggestions for future research.
    """)

    st.info(
        "Please do not include passwords, personal "
        "information, confidential security findings "
        "or sensitive organisational data."
    )

    st.markdown(
        f"### [Submit Feedback on GitHub]"
        f"({REPO}/issues/new)"
    )

    st.caption(
        "Feedback is submitted through GitHub Issues. "
        "This application does not collect or store "
        "feedback directly. Include the version, task, selected experience level, affected tool, observed and expected behaviour, supporting reference and suggested correction. A structured issue template is included in the candidate for use once published."
    )

    st.markdown(
        f"[View Existing Feedback]({REPO}/issues)"
    )

# Footer
st.divider()

st.caption(
    f"Semantic Cybersecurity Assistant v{VERSION} | "
    "Effiong Okon Antai | Research Prototype"
)

st.caption(
    "Academic research extension with AI-assisted "
    "software development. Independent technical "
    "validation remains outstanding."
)
