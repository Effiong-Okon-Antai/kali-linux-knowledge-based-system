import json
import tempfile
import unittest
from pathlib import Path
from release_info import provenance, read_verified_result, VERSION

class ReleaseInfoTests(unittest.TestCase):
    def test_current_result(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"summary.json"
            result=dict(**provenance(),consistent_cases=56)
            p.write_text(json.dumps(result),encoding='utf-8')
            self.assertEqual(read_verified_result(p),result)
    def test_stale_result_rejected(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"summary.json"
            for key in provenance():
                result=provenance(); result[key]='old'
                p.write_text(json.dumps(result),encoding='utf-8')
                self.assertIsNone(read_verified_result(p),key)
    def test_missing_or_corrupt_result(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"summary.json"
            self.assertIsNone(read_verified_result(p))
            for v in ('{broken','[]','{}'):
                p.write_text(v,encoding='utf-8')
                self.assertIsNone(read_verified_result(p))
    def test_version(self):
        self.assertEqual(VERSION,'0.3.0-rc2')
