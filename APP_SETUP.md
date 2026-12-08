# Semantic Cybersecurity Assistant (SCA)

## Overview

A web-based extension of my 2025 MSc Cybersecurity research at Nottingham Trent University.

The application uses OWL, RDFLib and SPARQL to provide ontology-based cybersecurity tool recommendations according to selected tasks and experience levels.

## Live Application

https://semantic-cybersecurity-assistant.streamlit.app/

## Current Release

Version 0.1.0 — 8 December 2026.

## Local Installation

With Python installed, open a terminal in the repository root and run:

```bash
python -m pip install -r requirements.txt
python -m unittest discover -s tests
python -m streamlit run app.py
```

## Testing and Validation

- Five automated query engine tests passed.
- Automated retrieval checks covered 42 task and skill-level combinations.
- Five selected live functional tests passed.
- Public Streamlit deployment completed successfully.

## Technical Limitations

The application uses saved ontology inferences rather than live SWRL reasoning. It does not execute cybersecurity tools.

Independent validation of recommendation quality remains ongoing.

## Research and Development

Original MSc research: 2025.

AI-assisted web application extension: December 2026.

Researcher: Effiong Okon Antai.

## Ethical Use

This application is intended for cybersecurity education, research and authorised security assessment planning only.
