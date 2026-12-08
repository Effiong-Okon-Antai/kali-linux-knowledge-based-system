# Semantic Cybersecurity Assistant — development prototype
Copy app.py, ontology_engine.py, requirements.txt and tests/ into the existing repository root alongside the unchanged inferred OWL file. Do not replace the original research files.

With Python installed, open a terminal in the repository root:

```
python -m pip install -r requirements.txt
python -m unittest discover -s tests
python -m streamlit run app.py
```

The query engine was tested against the uploaded October 2026 repository snapshot: 5 unit tests passed, including all 42 task/skill combinations. This checks retrieval against stored graph relationships, not independent recommendation accuracy. Streamlit was unavailable in the build environment, so the UI has not been run. No live SWRL reasoning or tool execution is performed. Review and understand the AI-assisted extension before publishing; preserve original research authorship and distinguish this later development.
