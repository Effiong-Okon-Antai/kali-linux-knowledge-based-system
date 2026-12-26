"""Optional independent OWL/SWRL cross-check using HermiT + Owlready2/Java.
Checks named domain assertions, not every possible OWL consequence.
"""
from pathlib import Path
from tempfile import TemporaryDirectory
from rdflib import Graph, Namespace, RDF, RDFS
from owlready2 import World, sync_reasoner
ROOT=Path(__file__).resolve().parents[1]
K=Namespace('http://www.semanticweb.org/milli/ontologies/2025/6/KaliLinuxTools#')
def verify():
    source=Graph().parse(ROOT/'kali_linux_tool_recommendation_ontology.owl',format='turtle')
    stored=Graph().parse(ROOT/'kali_linux_tool_recommendation_inferred.owl',format='turtle')
    tools=set(source.subjects(K.isUsedFor,None))
    with TemporaryDirectory() as d:
        path=Path(d)/'source.rdf';source.serialize(path,format='xml')
        world=World();onto=world.get_ontology(path.as_uri()).load()
        with onto:sync_reasoner(world,infer_property_values=True,debug=0)
        inf=world.as_rdflib_graph()
        lines=['HermiT OWL consistency/classification run: completed without reported inconsistency.']
        for p in (RDF.type,K.isFollowedBy,K.SuggestedToolChain,K.isRelatedTo):
            expected={(t,z) for t in tools for z in stored.objects(t,p) if str(z).startswith(str(K))}
            actual={(t,z) for t in tools for z in inf.objects(t,p) if str(z).startswith(str(K))}
            # HermiT returns most-specific types; close them over source subclass axioms.
            if p==RDF.type:
                changed=True
                while changed:
                    prior=len(actual)
                    actual|={(t,parent) for t,c in actual for parent in source.objects(c,RDFS.subClassOf)}
                    changed=len(actual)>prior
            diff=expected^actual
            lines.append(f'{str(p).rsplit("#",1)[-1]}: {len(expected)} stored / {len(actual)} reasoner-derived; {len(diff)} differences.')
            if diff:
                print('\n'.join(lines));raise AssertionError(diff)
    return '\n'.join(lines)+'\n'
if __name__=='__main__':
    summary=verify();print(summary)
    (ROOT/'validation/hermit_report.txt').write_text(summary,encoding='utf-8')
