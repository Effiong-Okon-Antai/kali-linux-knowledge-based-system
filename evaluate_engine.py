"""Reproducible retrieval and coverage benchmark; not expert validation."""
import csv
import json
import platform
import statistics
from pathlib import Path
from datetime import datetime, timezone
from release_info import provenance
from time import perf_counter
import rdflib
from ontology_engine import K, load_graph, label, choices, recommend


def main():
    root = Path(__file__).resolve().parent
    output = root / 'evaluation_results'
    output.mkdir(exist_ok=True)
    g = load_graph()
    tasks = choices(g, K.isUsedFor)
    levels = choices(g, K.requiresSkillLevel)
    tools = set(g.subjects(K.isUsedFor, None))
    rows = []
    repeats = 5
    for task in tasks:
        for level in [None] + levels:
            expected = set(g.subjects(K.isUsedFor, task))
            if level is not None:
                expected &= set(g.subjects(K.requiresSkillLevel, level))
            recommend(g, task, level)  # warm-up, excluded from timings
            timings = []
            consistent = True
            for _ in range(repeats):
                start = perf_counter()
                actual = recommend(g, task, level)
                timings.append((perf_counter() - start) * 1000)
                consistent &= set(actual) == expected
            rows.append(dict(task=label(g, task), level='All levels' if level is None else label(g, level), matches=len(actual), tools='; '.join(label(g,t) for t in actual), consistent=consistent, mean_ms=round(statistics.mean(timings),3), min_ms=round(min(timings),3), max_ms=round(max(timings),3)))
    with (output / 'query_results.csv').open('w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader(); writer.writerows(rows)
    gaps = []
    for tool in sorted(tools, key=lambda t: label(g,t)):
        gaps.append(dict(tool=label(g,tool), missing_description=not any(str(v).strip() for v in g.objects(tool,K.hasDescription)), missing_skill=not any(g.objects(tool,K.requiresSkillLevel)), missing_category=not any(g.objects(tool,K.belongsToCategory)), no_next_tool=not any(g.objects(tool,K.isFollowedBy))))
    with (output / 'tool_coverage.csv').open('w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=list(gaps[0]))
        writer.writeheader(); writer.writerows(gaps)
    filtered = [r for r in rows if r['level'] != 'All levels']
    summary = dict(tasks=len(tasks), skill_levels=len(levels), task_linked_tools=len(tools), filtered_combinations=len(filtered), total_query_cases=len(rows), consistent_cases=sum(r['consistent'] for r in rows), empty_filtered_cases=sum(r['matches']==0 for r in filtered), mean_query_ms=round(statistics.mean(r['mean_ms'] for r in rows),3), min_query_ms=min(r['min_ms'] for r in rows), max_query_ms=max(r['max_ms'] for r in rows), repeats_per_case=repeats, missing_descriptions=sum(r['missing_description'] for r in gaps), no_next_tool=sum(r['no_next_tool'] for r in gaps), python=platform.python_version(), rdflib=rdflib.__version__, platform=platform.platform(), generated_at=datetime.now(timezone.utc).isoformat(), missing_skill=sum(r['missing_skill'] for r in gaps), missing_category=sum(r['missing_category'] for r in gaps), tools_with_related=sum(bool(set(g.objects(t,K.isRelatedTo)) | set(g.subjects(K.isRelatedTo,t))) for t in tools), **provenance(), limitation='Consistency against stored graph only. Empty results and absent next-tool links are not necessarily defects. Timings are local warmed query measurements, not web latency.')
    (output/'summary.json').write_text(json.dumps(summary,indent=2),encoding='utf-8')
    print(json.dumps(summary,indent=2))
    if not all(r['consistent'] for r in rows):
        raise SystemExit(1)

if __name__ == '__main__':
    main()
