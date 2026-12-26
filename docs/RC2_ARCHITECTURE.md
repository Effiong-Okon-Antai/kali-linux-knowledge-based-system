# Current release architecture — v0.3.0-rc2

The original research architecture is preserved in SYSTEM_ARCHITECTURE.md as historical context; this describes the local web candidate.

## Offline knowledge preparation

```mermaid
flowchart TD
    A[Asserted OWL graph] --> B[Positive SWRL subset materialisation]
    B --> C[Stored inferred OWL graph]
    A --> D[SHACL completeness checks]
    C --> D
    A --> E[HermiT optional cross-check]
    C --> E
    C --> F[SPARQL regression and evaluation]
    D --> G[Version-bound validation report]
    F --> G
```

The materialiser supports this project's positive named class and object-property atoms, tool subclass closure and symmetric-property closure. It is not a complete OWL DL reasoner. HermiT comparison is limited to named tool types and the listed object properties. OWL open-world semantics do not imply missing statements are false; SHACL supplies explicit closed-world data checks.

## Runtime application

```mermaid
flowchart TD
    U[Streamlit task and level selectors] --> P[Python recommendation engine]
    P --> Q[SPARQL using RDFLib]
    Q --> I[Stored inferred OWL graph]
    I --> Q
    Q --> P
    P --> R[Read-only tool cards and CSV]
    G[Version-matched local evidence] --> T[Technical evaluation dashboard]
```

No live SWRL or cybersecurity tool execution. Recommendations require inferred SuggestedTool membership, an asserted task relationship and optional experience-level equality. Related tools are non-sequential associations, not required stages. Optional next-tool links have contextual rationales and are not independently validated optimised workflows.

The current dashboard reads generated JSON and rejects missing, invalid JSON or mismatched release/input hashes rather than substituting historical figures. Hashes identify inputs; they are not cryptographic attestations of independently performed tests. Local generated result files should be kept with logs and the exact candidate version.
