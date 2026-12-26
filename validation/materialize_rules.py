"""Deterministic materialiser for the project's limited, positive SWRL subset.
Not a general OWL DL reasoner. Unsupported atoms cause a hard failure.
"""
from pathlib import Path
from rdflib import Graph, Namespace, RDF, RDFS, OWL
from rdflib.collection import Collection
ROOT=Path(__file__).resolve().parents[1]
K=Namespace('http://www.semanticweb.org/milli/ontologies/2025/6/KaliLinuxTools#')
S=Namespace('http://www.w3.org/2003/11/swrl#')
A=Namespace('http://swrl.stanford.edu/ontologies/3.3/swrla.owl#')
SOURCE=ROOT/'kali_linux_tool_recommendation_ontology.owl'
TARGET=ROOT/'kali_linux_tool_recommendation_inferred.owl'
def materialize(source=SOURCE):
    g=Graph().parse(source,format='turtle')
    variables=set(g.subjects(RDF.type,S.Variable))
    def pattern(atom):
        typ=g.value(atom,RDF.type)
        if typ==S.ClassAtom:return (g.value(atom,S.argument1), RDF.type,g.value(atom,S.classPredicate))
        if typ==S.IndividualPropertyAtom:return (g.value(atom,S.argument1),g.value(atom,S.propertyPredicate),g.value(atom,S.argument2))
        raise ValueError(f'Unsupported SWRL atom: {typ}')
    rules=[]
    for r in g.subjects(RDF.type,S.Imp):
        if g.value(r,A.isRuleEnabled) is not None and not g.value(r,A.isRuleEnabled).toPython():continue
        rules.append(([pattern(a) for a in Collection(g,g.value(r,S.body))],
                      [pattern(a) for a in Collection(g,g.value(r,S.head))]))
    tools=set(g.subjects(K.isUsedFor,None))
    while True:
        before=len(g)
        for t in tools:
            for c in list(g.objects(t,RDF.type)):
                for parent in list(g.objects(c,RDFS.subClassOf)):
                    g.add((t,RDF.type,parent))
        for p in g.subjects(RDF.type,OWL.SymmetricProperty):
            for x,y in list(g.subject_objects(p)):g.add((y,p,x))
        for body,head in rules:
            bindings=[{}]
            for atom in body:
                new=[]
                for b in bindings:
                    query=tuple(b.get(x) if x in variables else x for x in atom)
                    for triple in g.triples(query):
                        out=b.copy()
                        for x,val in zip(atom,triple):
                            if x in variables:
                                if x in out and out[x]!=val:break
                                out[x]=val
                        else:new.append(out)
                bindings=new
            for b in bindings:
                for atom in head:
                    if any(x in variables and x not in b for x in atom):raise ValueError('Unbound head variable')
                    g.add(tuple(b.get(x,x) for x in atom))
        if len(g)==before:break
    return g
if __name__=='__main__':
    g=materialize()
    g.serialize(TARGET,format='turtle')
    print(f'Positive SWRL subset materialised: {len(g)} triples (not full OWL DL validation).')
