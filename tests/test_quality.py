import csv
import unittest
from pathlib import Path
from rdflib import Graph, RDF, RDFS, OWL, Literal
from rdflib.compare import isomorphic
from ontology_engine import K, load_graph, label, choices, recommend, next_tools, related_tools, match_heading
from validation.materialize_rules import materialize
from validation.validate_ontology import check
ROOT=Path(__file__).resolve().parents[1]
class QualityTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.g=load_graph()
        cls.tools=set(cls.g.subjects(K.isUsedFor,None))
    def test_total_coverage(self):
        self.assertEqual(len(self.tools),31)
        self.assertEqual(len(set(self.g.objects(None,K.isUsedFor))),14)
        self.assertEqual(set(self.g.subjects(RDF.type,K.Tool)),self.tools)
    def test_data_quality(self):
        for file in ['kali_linux_tool_recommendation_ontology.owl','kali_linux_tool_recommendation_inferred.owl']:
            ok,_,report=check(ROOT/file)
            self.assertTrue(ok,report)
    def test_fresh_inference(self):
        self.assertTrue(isomorphic(self.g,materialize()),'Stored candidate differs from deterministic rule materialisation')
    def test_skill_classification(self):
        for t in self.tools:
            classes={K.BeginnerTool,K.IntermidiateTool,K.AdvancedTool}
            expected={ {K.Beginner:K.BeginnerTool,K.Intermediate:K.IntermidiateTool,K.Advanced:K.AdvancedTool}[self.g.value(t,K.requiresSkillLevel)] }
            self.assertEqual(set(self.g.objects(t,RDF.type))&classes,expected)
            self.assertNotIn((t,RDF.type,K.UserLevel),self.g)
    def test_category_classification(self):
        for t in self.tools:
            categories=set(self.g.objects(t,K.belongsToCategory))
            expected={K['Rec'+str(c).rsplit('#Cat',1)[1]] for c in categories}
            rec={c for c in self.g.objects(t,RDF.type) if str(c).startswith(str(K)+'Rec')}
            self.assertEqual(rec,expected)
            self.assertIn((t,RDF.type,K.SuggestedTool),self.g)
    def test_disjointness(self):
        for a,b in self.g.subject_objects(OWL.disjointWith):
            self.assertFalse(set(self.g.subjects(RDF.type,a))&set(self.g.subjects(RDF.type,b)))
    def test_no_duplicate_active_labels(self):
        for predicate in [K.isUsedFor,K.belongsToCategory,K.requiresSkillLevel]:
            nodes=set(self.g.objects(None,predicate))
            labels=[label(self.g,n).casefold() for n in nodes]
            self.assertEqual(len(labels),len(set(labels)))
    def test_reported_data_defects(self):
        self.assertIn('network',str(self.g.value(K.Ettercap,K.hasDescription)).lower())
        self.assertEqual(str(self.g.value(K.Ettercap,K.hasCommand)),'ettercap')
        self.assertIn('forensic',str(self.g.value(K.Autopsy,K.hasDescription)).lower())
        self.assertEqual(str(self.g.value(K.Autopsy,K.hasCommand)),'autopsy')
        self.assertEqual(self.g.value(K.Netdiscover,K.requiresSkillLevel),K.Beginner)
        self.assertEqual(self.g.value(K.Unicornscan,K.requiresSkillLevel),K.Intermediate)
        self.assertEqual(self.g.value(K.Searchsploit,K.requiresSkillLevel),K.Beginner)
        self.assertEqual(self.g.value(K.Armitage,K.requiresSkillLevel),K.Advanced)
        for t in [K.Hashcat,K.Hydra,K.JohnTheRipper]:
            self.assertEqual(self.g.value(t,K.belongsToCategory),K.CatPasswordAudit)
        for t in [K.Dradis,K.MagicTree]:
            self.assertEqual(self.g.value(t,K.belongsToCategory),K.CatReporting)
        for t in [K.Metasploit,K.Armitage]:
            self.assertEqual(self.g.value(t,K.belongsToCategory),K.CatExploitationFramework)
        self.assertEqual(self.g.value(K.BurpSuite,K.belongsToCategory),K.CatWebTesting)
        self.assertEqual(label(self.g,K.ExploitVulneraability),'Exploit Vulnerability')
        self.assertEqual(label(self.g,K.CrackPassWord),'Crack Password')
        self.assertEqual(label(self.g,K.ReportFindingTools),'Report Findings')
    def test_additional_audit_defects(self):
        self.assertIn('firmware',str(self.g.value(K.Binwalk,K.hasDescription)).lower())
        self.assertEqual(self.g.value(K.Binwalk,K.belongsToCategory),K.CatFirmwareAnalysis)
        self.assertIn('vulnerability',str(self.g.value(K.OpenVAS,K.hasDescription)).lower())
        self.assertEqual(str(self.g.value(K.Tcpdump,K.riskLevel)),'Medium')
        self.assertEqual(str(self.g.value(K.Tcpdump,K.preferredPhase)),'Network Traffic Analysis')
    def test_relationships_are_reviewed_and_acyclic(self):
        with (ROOT/'validation/relationship_review.csv').open() as f:
            rows=list(csv.DictReader(f))
        actual=set(self.g.subject_objects(K.isFollowedBy))
        expected={(K[r['source']],K[r['target']]) for r in rows if r['relationship']=='isFollowedBy'}
        self.assertEqual(actual,expected)
        self.assertEqual(actual,set(self.g.subject_objects(K.SuggestedToolChain)))
        self.assertTrue(all(a!=b and a in self.tools and b in self.tools for a,b in actual))
        self.assertFalse(list(self.g.query('SELECT ?x WHERE { ?x <'+str(K.isFollowedBy)+'>+ ?x }')))
        self.assertIn(K.Wireshark,next_tools(self.g,K.Tcpdump))
        self.assertIn(K.Nmap,related_tools(self.g,K.Zenmap))
    def test_related_links_match_review_register(self):
        with (ROOT/'validation/relationship_review.csv').open(encoding='utf-8',newline='') as f:
            rows=list(csv.DictReader(f))
        related={(K[r['source']],K[r['target']]) for r in rows if r['relationship']=='isRelatedTo'}
        self.assertEqual(len(related),8)
        self.assertEqual(set(self.g.subject_objects(K.isRelatedTo)),related | {(b,a) for a,b in related})
        self.assertTrue(all(a != b and a in self.tools and b in self.tools for a,b in related))
        self.assertTrue(all(r['rationale'].strip() and 'pending' in r['review_status'] for r in rows))
    def test_new_reporting_links_are_contextual(self):
        for source in (K.Volatility,K.Nikto,K.Binwalk,K.Wireshark):
            self.assertEqual(next_tools(self.g,source),[K.Dradis])
        self.assertFalse(next_tools(self.g,K.Searchsploit))
        self.assertFalse(next_tools(self.g,K.MSFVenom))
        self.assertIn(K.Metasploit,related_tools(self.g,K.MSFVenom))
    def test_audit_maintenance_and_skill_rationale(self):
        with (ROOT/'validation/tool_audit.csv').open(encoding='utf-8',newline='') as f:
            rows={r['tool_id']:r for r in csv.DictReader(f)}
        self.assertEqual({K[i] for i in rows},self.tools)
        for key,row in rows.items():
            self.assertEqual(row['proposed_skill'],label(self.g,self.g.value(K[key],K.requiresSkillLevel)))
            self.assertTrue(row['skill_rationale'].strip())
            self.assertTrue(row['maintenance_status'].strip())
            self.assertEqual(row['human_review'],'Pending')
        self.assertIn('discontinued',rows['MITMf']['maintenance_status'])
        self.assertIn('unconfirmed',rows['MagicTree']['maintenance_status'])
        self.assertIn('unconfirmed',rows['Armitage']['maintenance_status'])
    def test_original_queries(self):
        expected={'password_cracking.rq':3,'skill_level_filtering.rq':11,
                  'suggested_tools.rq':31,'tool_sequencing.rq':8,'tool_reachability.rq':9}
        for file,count in expected.items():
            with self.subTest(file=file):
                self.assertEqual(len(list(self.g.query((ROOT/'queries'/file).read_text()))),count)
    def test_provisional_benchmark(self):
        with (ROOT/'benchmarks/expected_recommendations.csv').open() as f:
            for row in csv.DictReader(f):
                result={str(t).rsplit('#',1)[-1] for t in recommend(self.g,K[row['task_id']])}
                self.assertEqual(result,set(row['candidate_tool_ids'].split(';')))
                self.assertEqual(row['independent_review'],'Pending')
    def test_inferred_class_gate(self):
        g=load_graph()
        g.remove((K.Autopsy,RDF.type,K.SuggestedTool))
        self.assertNotIn(K.Autopsy,recommend(g,K.AnalyzeArtifacts))
    def test_grammar(self):
        self.assertEqual(match_heading(0),'0 Matching Tools')
        self.assertEqual(match_heading(1),'1 Matching Tool')
        self.assertEqual(match_heading(2),'2 Matching Tools')
