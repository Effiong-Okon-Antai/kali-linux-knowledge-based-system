"""Read-only retrieval from the offline-materialised research ontology."""
from pathlib import Path
from rdflib import Graph, Namespace, RDFS
K = Namespace('http://www.semanticweb.org/milli/ontologies/2025/6/KaliLinuxTools#')
ROOT = Path(__file__).resolve().parent

def load_graph():
    return Graph().parse(ROOT / 'kali_linux_tool_recommendation_inferred.owl', format='turtle')

def label(g, node):
    labels = list(g.objects(node, RDFS.label))
    en = sorted(str(x) for x in labels if getattr(x, 'language', None) == 'en')
    return (en or sorted(map(str, labels)) or [str(node).rsplit('#', 1)[-1]])[0]

def choices(g, predicate):
    return sorted(set(g.objects(None,predicate)), key=lambda n: (label(g,n).casefold(),str(n)))

def recommend(g, task, level=None):
    query = """SELECT DISTINCT ?tool WHERE {
        ?tool a kali:SuggestedTool ; kali:isUsedFor ?task .
        OPTIONAL { ?tool kali:requiresSkillLevel ?skill }
        FILTER (!BOUND(?selected) || ?skill = ?selected)
    }"""
    bindings = {'task': task}
    if level is not None:
        bindings['selected'] = level
    return sorted({r.tool for r in g.query(query, initNs={'kali':K}, initBindings=bindings)},
                  key=lambda n: (label(g,n).casefold(),str(n)))

def next_tools(g, tool):
    """Only curated or inferred documented sequences, never execute tools."""
    candidates = set(g.objects(tool, K.isFollowedBy)) | set(g.objects(tool, K.SuggestedToolChain))
    return sorted(candidates, key=lambda n: (label(g,n).casefold(),str(n)))

def related_tools(g, tool):
    """Non-directional relationships are not workflow steps."""
    candidates = set(g.objects(tool,K.isRelatedTo)) | set(g.subjects(K.isRelatedTo,tool))
    return sorted(candidates-{tool},key=lambda n:(label(g,n).casefold(),str(n)))

def match_heading(count):
    return f"{count} Matching Tool" + ("" if count == 1 else "s")
