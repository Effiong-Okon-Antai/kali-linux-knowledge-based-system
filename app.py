
import csv
import io
import re
import streamlit as st

from ontology_engine import (
    K, load_graph, label, choices, recommend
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
def graph():
    return load_graph()

g = graph()

def readable(node):
    name = label(g, node)
    name = re.sub(r"([a-z])([A-Z])", r"\1 \2", name)
    return name.replace("_", " ")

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
    st.caption("Version 0.2.0")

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

    a, b, c = st.columns(3)
    a.metric("Cybersecurity Tools", len(tools))
    b.metric("Cybersecurity Tasks", len(tasks))
    c.metric("Experience Levels", len(levels))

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

    st.subheader(f"{len(results)} Matching Tools")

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
        next_tool = values(tool, K.isFollowedBy)

        with st.container(border=True):

            st.subheader(readable(tool))
            st.write(description)

            col1, col2 = st.columns(2)

            with col1:
                st.markdown("**Experience Level**")
                st.write(skill)

            with col2:
                st.markdown("**Tool Category**")
                st.write(category)

            st.markdown("**Recorded Next-Tool Relationships**")
            st.write(next_tool)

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
            "Next Tool": next_tool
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

    st.subheader("Query Performance")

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

    st.subheader("Ontology Coverage")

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
        "not live performance measurements of version 0.2.0."
    )

    st.markdown(
        f"[View Supporting Evaluation Files]"
        f"({REPO}/tree/main/evidence/evaluation)"
    )

    st.markdown(
        f"[View Automated Evaluation Run]"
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
- Automated testing and GitHub Actions
    """)

    st.subheader("System Architecture")

    st.code("""
User Interface (Streamlit)
            |
Python Recommendation Engine
            |
      SPARQL / RDFLib
            |
    OWL Knowledge Base
            |
    Tool Recommendations
    """, language="text")

    st.subheader("Development Timeline")

    st.markdown("""
- **2025:** Original MSc cybersecurity research.
- **October 2026:** Additional ontology validation.
- **December 2026:** AI-assisted web application extension.
- **December 2026:** Version 0.1.0 and automated evaluation.
- **Version 0.2.0:** Enhanced interface and research dashboard.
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
        "feedback directly."
    )

    st.markdown(
        f"[View Existing Feedback]({REPO}/issues)"
    )

# Footer
st.divider()

st.caption(
    "Semantic Cybersecurity Assistant v0.2.0 | "
    "Effiong Okon Antai | Research Prototype"
)

st.caption(
    "Academic research extension with AI-assisted "
    "software development. Independent technical "
    "validation remains outstanding."
)
