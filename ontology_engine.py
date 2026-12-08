from pathlib import Path
from rdflib import Graph, Namespace, RDFS
K = Namespace('http://www.semanticweb.org/milli/ontologies/2025/6/KaliLinuxTools#')
ROOT = Path(__file__).resolve().parent

def load_graph():
    return Graph().parse(ROOT / 'kali_linux_tool_recommendation_inferred.owl', format='turtle')

def label(g, node):
    return str(g.value(node, RDFS.label) or str(node).rsplit('#',1)[-1])

def choices(g, predicate):
    return sorted(set(g.objects(None,predicate)), key=lambda n: label(g,n).lower())

def recommend(g, task, level=None):
    query = '''SELECT DISTINCT ?tool WHERE { ?tool kali:isUsedFor ?task . OPTIONAL { ?tool kali:requiresSkillLevel ?skill } FILTER (!BOUND(?selected) || ?skill = ?selected) }'''
    bindings = {'task':task}
    if level is not None: bindings['selected']=level
    return sorted({r.tool for r in g.query(query, initNs={'kali':K}, initBindings=bindings)},key=lambda n:label(g,n).lower())
