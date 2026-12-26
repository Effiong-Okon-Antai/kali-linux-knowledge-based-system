"""SHACL structural validation; deliberately separate from OWL and expert evaluation."""
from pathlib import Path
from rdflib import Graph
from pyshacl import validate
ROOT=Path(__file__).resolve().parents[1]
def check(path):
    g=Graph().parse(path,format='turtle')
    return validate(g,shacl_graph=Graph().parse(ROOT/'validation/ontology_shapes.ttl',format='turtle'),inference='rdfs',advanced=True)
if __name__=='__main__':
    lines=[]
    for file in ('kali_linux_tool_recommendation_ontology.owl','kali_linux_tool_recommendation_inferred.owl'):
        ok, report, text=check(ROOT/file)
        print(file, 'PASS' if ok else 'FAIL',text)
        lines.append(f'{file}: {"PASS" if ok else "FAIL"}\n{text}')
    path=ROOT/'validation/shacl_report.txt'
    path.write_text('\n'.join(lines),encoding='utf-8')
    raise SystemExit(any('FAIL' in line for line in lines))
