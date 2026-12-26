import unittest
from pathlib import Path
from streamlit.testing.v1 import AppTest
ROOT=Path(__file__).resolve().parents[1]
class AppSmokeTests(unittest.TestCase):
    def test_tool_finder_and_singular(self):
        app=AppTest.from_file(str(ROOT/'app.py'),default_timeout=30).run()
        self.assertFalse(app.exception)
        self.assertEqual(len(app.selectbox),2)
        # Pick one-result task through the user-facing option list.
        from ontology_engine import K
        app.selectbox[0].select(K.AnalyzeArtifacts).run()
        self.assertFalse(app.exception)
        self.assertIn('1 Matching Tool',[x.value for x in app.subheader])
        self.assertNotIn('1 Matching Tools',[x.value for x in app.subheader])
        app.selectbox[1].select(K.Advanced).run()
        self.assertFalse(app.exception)
        self.assertIn('0 Matching Tools',[x.value for x in app.subheader])
    def test_other_pages(self):
        app=AppTest.from_file(str(ROOT/'app.py'),default_timeout=30).run()
        for page in ('Technical Evaluation','Research & Methodology','Feedback'):
            app.radio[0].set_value(page).run()
            self.assertFalse(app.exception,page)
    def test_candidate_views_and_feedback_destinations(self):
        app=AppTest.from_file(str(ROOT/'app.py'),default_timeout=30).run()
        self.assertTrue(any('Version 0.3.0-rc2' in str(x.value) for x in app.caption))
        app.radio[0].set_value('Technical Evaluation').run()
        self.assertFalse(app.exception)
        self.assertIn('Current release evaluation',[x.value for x in app.subheader])
        self.assertIn('Historical baseline (unchanged)',[x.value for x in app.subheader])
        self.assertIn('Coverage comparison',[x.value for x in app.subheader])
        app.radio[0].set_value('Research & Methodology').run()
        self.assertIn('Experience level framework (provisional)',[x.value for x in app.subheader])
        app.radio[0].set_value('Feedback').run()
        self.assertTrue(any('Effiong-Okon-Antai/kali-linux-knowledge-based-system/issues/new' in str(x.value) for x in app.markdown))
        self.assertTrue(any('Effiong-Okon-Antai/kali-linux-knowledge-based-system/issues)' in str(x.value) for x in app.markdown))
