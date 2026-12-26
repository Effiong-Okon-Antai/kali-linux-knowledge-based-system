> **Historical evidence (pre-v0.3.0).** Results, screenshots and claims below describe earlier versions. For the review candidate, see [v0.3.0 validation report](V030_VALIDATION_REPORT.md). Historical evidence is not a fresh validation result.

# Semantic Cybersecurity Assistant

## Technical Evaluation, Performance Benchmarking and Ontology Coverage Analysis

**Author:** Effiong Okon Antai  
**Version:** 0.1.0  
**Evaluation date:** 8 December 2026  
**Research area:** Cybersecurity, Semantic Web and Knowledge-Based Systems

## 1. Executive Summary

The Semantic Cybersecurity Assistant is an ontology-driven cybersecurity tool recommendation system developed as an extension of my MSc Cybersecurity research at Nottingham Trent University.

The system enables users to identify relevant cybersecurity tools based on their selected cybersecurity tasks and experience levels.

This technical evaluation investigates the consistency, performance, knowledge coverage and reproducibility of the system.

The automated evaluation identified 31 task-linked cybersecurity tools across 14 cybersecurity tasks and three experience levels. All 56 evaluated query scenarios returned results consistent with the relationships recorded in the ontology, with a mean query execution time of 5.069 milliseconds.

The findings establish a functional baseline for further development and independent technical validation.

## 2. Research Background

The original research project, titled "A Semantically Developed Knowledge-Based System for Deploying Kali Linux Tools", was undertaken in 2025 as part of my MSc Cybersecurity programme at Nottingham Trent University.

The research explored the application of semantic technologies to structured cybersecurity knowledge representation and tool selection.

The original research incorporated:

- Web Ontology Language (OWL)
- Semantic Web Rule Language (SWRL)
- SPARQL query language
- Ontology reasoning
- Cybersecurity task classification
- Experience-based tool recommendations
- Tool sequencing relationships

In December 2026, the research was extended through an AI-assisted software implementation into an interactive web application, enabling users to access the stored cybersecurity knowledge through a browser-based interface.

## 3. Research Objectives

The objectives of this technical evaluation are to:

1. Assess the consistency of ontology-based tool retrieval.
2. Evaluate experience-level filtering.
3. Measure query execution performance.
4. Assess ontology knowledge coverage.
5. Identify potential knowledge representation gaps.
6. Establish a reproducible automated evaluation process.
7. Provide a baseline for future independent validation.

## 4. System Architecture

The application comprises five principal components:

- **Presentation layer:** Streamlit web interface.
- **Application layer:** Python-based recommendation engine.
- **Query layer:** SPARQL and RDFLib.
- **Knowledge layer:** OWL ontology containing cybersecurity tool relationships and stored inferences.
- **Evaluation layer:** Automated unit testing, performance benchmarking and GitHub Actions.

The application retrieves knowledge from the stored inferred ontology. It does not perform live SWRL reasoning or execute cybersecurity tools.

### Logical Architecture

```text
User
  |
Streamlit Web Interface
  |
Python Recommendation Engine
  |
SPARQL / RDFLib
  |
OWL Knowledge Base
  |
Tool Recommendations
```

## 5. Evaluation Methodology

The evaluation was executed through GitHub Actions using an automated Python evaluation script.

### 5.1 Query Scenarios

The evaluation comprised:

| Scenario | Number |
|---|---:|
| Unfiltered cybersecurity task queries | 14 |
| Task and experience-level combinations | 42 |
| Total query scenarios | 56 |
| Timed repetitions per scenario | 5 |
| Total timed query executions | 280 |

The experience levels evaluated were:

- Beginner
- Intermediate
- Advanced

### 5.2 Retrieval Consistency

SPARQL recommendation results were compared against the expected relationships directly recorded in the RDF graph.

A scenario was considered consistent when the returned tool set matched the expected tool set derived from the stored ontology.

This methodology evaluates retrieval correctness relative to the knowledge base rather than independent cybersecurity recommendation accuracy.

### 5.3 Performance Benchmarking

Each query scenario was executed five times for performance measurement.

The evaluation recorded minimum, mean and maximum query execution times.

These measurements represent warmed query execution within the evaluation environment and exclude network latency, application startup and web interface rendering.

## 6. Evaluation Environment

| Component | Configuration |
|---|---|
| Execution platform | GitHub Actions |
| Operating system | Linux x86-64 |
| Python version | 3.11.18 |
| RDFLib version | 7.5.0 |
| Application framework | Streamlit |
| Knowledge representation | OWL/RDF |
| Query language | SPARQL |

The evaluated ontology was identified using the following SHA-256 fingerprint:

```text
bea139fb7b23eedb978b79b8d4946a1ca4302c242fb978ddd7ccdda890f0ded1
```

This fingerprint supports verification of the exact ontology evaluated.

## 7. Technical Evaluation Results

### 7.1 Functional Consistency

| Metric | Result |
|---|---:|
| Cybersecurity tasks | 14 |
| Task-linked cybersecurity tools | 31 |
| Experience levels | 3 |
| Evaluated query scenarios | 56 |
| Consistent query scenarios | 56 |
| Inconsistent query scenarios | 0 |
| Retrieval consistency | 100% |

All evaluated scenarios returned results consistent with the relationships recorded in the stored ontology.

### 7.2 Query Performance

| Performance metric | Result |
|---|---:|
| Minimum query execution time | 4.698 ms |
| Mean query execution time | 5.069 ms |
| Maximum query execution time | 15.982 ms |
| Timed repetitions per scenario | 5 |
| Total timed query executions | 280 |

The observed results demonstrate low query execution times for the evaluated ontology and computing environment.

Further benchmarking would be required to establish performance under larger datasets, concurrent users and production workloads.

## 8. Ontology Coverage Analysis

### 8.1 Experience-Level Coverage

| Coverage metric | Result |
|---|---:|
| Possible task and experience-level combinations | 42 |
| Combinations returning recommendations | 18 |
| Combinations returning no recommendations | 24 |
| Non-empty combination coverage | 42.86% |

The empty combinations indicate that no matching task and experience-level relationship was returned from the stored ontology.

These results do not automatically represent system failures. However, they identify opportunities to investigate whether additional knowledge relationships are appropriate.

### 8.2 Knowledge Completeness

| Attribute | Recorded coverage |
|---|---:|
| Task-linked cybersecurity tools | 31 |
| Tools with descriptions | 29 |
| Tools without descriptions | 2 |
| Tools with next-tool relationships | 6 |
| Tools without next-tool relationships | 25 |

The evaluation identifies opportunities to improve descriptive information and investigate additional tool sequencing relationships.

Not every cybersecurity tool requires a subsequent tool relationship. Any proposed additions should be based on technically appropriate cybersecurity workflows.

## 9. Key Findings

The evaluation produced the following findings:

1. The recommendation engine consistently retrieves relationships recorded in the evaluated ontology.
2. Experience-level filtering operates consistently across the evaluated scenarios.
3. Query execution performance is suitable for continued prototype development.
4. Some task and experience-level combinations currently return no recommendations.
5. Additional descriptive information could improve knowledge completeness.
6. Tool sequencing relationships require further technical investigation.
7. Automated evaluation provides a repeatable mechanism for monitoring future changes.

## 10. Research Contribution and Practical Relevance

The project explores how semantic knowledge representation can support structured cybersecurity tool discovery and selection.

Potential application areas include:

- Cybersecurity education and training.
- University cybersecurity laboratories.
- Ethical hacking education.
- Cybersecurity knowledge management.
- Entry-level cybersecurity professional development.
- Security research and decision-support systems.

The application is intended to support informed tool selection rather than replace professional cybersecurity judgement.

All cybersecurity tools must be used within authorised, ethical and legally compliant environments.

## 11. Reproducibility

The project includes automated testing and evaluation through GitHub Actions.

The evaluation can also be reproduced locally using:

```bash
python -m pip install -r requirements.txt
python -m unittest discover -s tests -v
python evaluate_engine.py
```

### Supporting Evaluation Files

- Historical detailed query results (not in uploaded files; consult original release).
- Historical evaluation summary (not in uploaded files; consult original release).
- Historical ontology coverage results (not in uploaded files; consult original release).
- [Evaluation script](../evaluate_engine.py)
- [Automated tests](../tests/)
- [GitHub Actions workflow](../.github/workflows/evaluation.yml)

### Automated Evaluation Run

[GitHub Actions evaluation — 8 December 2026](https://github.com/Effiong-Okon-Antai/kali-linux-knowledge-based-system/actions/runs/48081678093
