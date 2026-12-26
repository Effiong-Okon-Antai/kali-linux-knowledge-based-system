# Local setup — v0.3.0-rc2

Extract this acknowledgement-only review copy to a new folder. Keep rc1 and the original tested rc2 separately. Do not overwrite or push the public repository.

Open Command Prompt from the extracted folder (File Explorer address bar: cmd).

    python --version
    python -m pip install -r requirements.txt
    python validation/run_checks.py
    python -m streamlit run app.py

The check runner prints the SHACL, regression and SPARQL results and generates current dashboard reports. The original Linux reports are archived. A fresh run generates reports matching this corrected review copy and your actual local measurements. Expect both graphs to conform, 29 passing tests and 56 consistent cases out of 56 for this build. Query timings vary. A report that does not match the candidate input hashes is not displayed as current.

Open the URL printed by Streamlit (usually http://localhost:8501). Stop the old rc1 server first with Ctrl+C if it is still running. To stop rc2, return to Command Prompt and press Ctrl+C.

Check Technical Evaluation, Research & Methodology, Feedback and selected tools (Autopsy, Volatility, Dradis, MITMf, Armitage). Check filtering, CSV export and mobile emulation again; verify link targets without posting a test issue. For other changes, regenerate the inferred graph first:

    python validation/regenerate_inferred.py
    python validation/run_checks.py

Optional separate reasoner check (Java and owlready2 required):

    python -m pip install -r requirements-reasoner.txt
    python validation/check_hermit.py

Do not deploy or merge until the maintainer approves. Current results are structural/retrieval checks, not independent expert certification.
