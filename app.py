import streamlit as st
from ontology_engine import K, load_graph, label, choices, recommend
st.set_page_config(page_title='Semantic Cybersecurity Assistant', page_icon='🛡️')
st.title('Semantic Cybersecurity Assistant')
st.caption('Research extension • Effiong Okon Antai • MSc Cybersecurity, NTU')
st.info('Educational decision support for authorised security work only. This application does not execute security tools.')
@st.cache_resource
def graph(): return load_graph()
g=graph()
task=st.selectbox('Cybersecurity task', choices(g,K.isUsedFor),format_func=lambda n:label(g,n))
level=st.selectbox('Experience level (exact match)',[None]+choices(g,K.requiresSkillLevel),format_func=lambda n:'All levels' if n is None else label(g,n))
results=recommend(g,task,level)
st.subheader(f'{len(results)} matching tools')
if not results: st.warning('No matching relationship is recorded in the ontology for this selection.')
for tool in results:
    with st.expander(label(g,tool),expanded=True):
        st.write(str(g.value(tool,K.hasDescription) or 'No description recorded.'))
        st.write('Recorded skill levels: '+', '.join(label(g,n) for n in g.objects(tool,K.requiresSkillLevel)))
        st.write('Recorded categories: '+', '.join(label(g,n) for n in g.objects(tool,K.belongsToCategory)))
        st.write('Recorded next-tool relationships: '+(', '.join(label(g,n) for n in g.objects(tool,K.isFollowedBy)) or 'None recorded'))
        st.caption('Relationships are ontology assertions, not independently validated optimal workflows.')
st.caption('Uses the saved 2026 inferred ontology via RDFLib/SPARQL. No live SWRL reasoning is performed.')
