import unittest
from ontology_engine import K,load_graph,choices,recommend
class EngineTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.g=load_graph()
    def test_tasks(self): self.assertEqual(len(choices(self.g,K.isUsedFor)),14)
    def test_levels(self): self.assertEqual(set(choices(self.g,K.requiresSkillLevel)),{K.Beginner,K.Intermediate,K.Advanced})
    def test_all_tasks(self):
        for task in choices(self.g,K.isUsedFor):
            self.assertEqual(set(recommend(self.g,task)),set(self.g.subjects(K.isUsedFor,task)))
    def test_filters(self):
        for task in choices(self.g,K.isUsedFor):
            for level in choices(self.g,K.requiresSkillLevel):
                expected=set(self.g.subjects(K.isUsedFor,task)) & set(self.g.subjects(K.requiresSkillLevel,level))
                self.assertEqual(set(recommend(self.g,task,level)),expected)
    def test_unknown(self): self.assertEqual(recommend(self.g,K.UnknownTask),[])
