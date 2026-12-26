"""Run release checks and produce a version/fingerprint-bound summary for the UI."""
import json
import platform
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from release_info import provenance

def run_script(relative, log=None):
    result = subprocess.run([sys.executable, str(ROOT/relative)], cwd=ROOT,
                            capture_output=True, text=True, encoding='utf-8',errors='replace')
    text = result.stdout + result.stderr
    print(text, end='')
    if log:
        (ROOT/log).write_text(text, encoding='utf-8')
    return result.returncode == 0

class Tee:
    def __init__(self, file): self.file=file
    def write(self, t):
        sys.stdout.write(t)
        self.file.write(t)
        return len(t)
    def flush(self): self.file.flush(); sys.stdout.flush()

def main():
    out = ROOT/'validation/check_results.json'
    # Never leave a prior report labelled as a current run if execution is interrupted.
    out.unlink(missing_ok=True)
    prior = provenance()
    shacl = run_script('validation/validate_ontology.py')
    with (ROOT/'validation/test_run.txt').open('w',encoding='utf-8') as f:
        suite = unittest.defaultTestLoader.discover(str(ROOT/'tests'))
        result = unittest.TextTestRunner(stream=Tee(f),verbosity=2).run(suite)
    evaluation = run_script('evaluate_engine.py','validation/evaluation_run.txt')
    metadata = provenance()
    stable = metadata == prior
    failed = len(result.failures)+len(result.errors)
    nonpass = failed+len(result.skipped)+len(result.expectedFailures)+len(result.unexpectedSuccesses)
    record = dict(**metadata, generated_at=datetime.now(timezone.utc).isoformat(),
                 python=platform.python_version(), platform=platform.platform(),
                 shacl_passed=shacl, tests_run=result.testsRun,
                 tests_passed=max(0,result.testsRun-nonpass),
                 tests_skipped=len(result.skipped), tests_success=result.wasSuccessful() and nonpass==0 and result.testsRun>0,
                 evaluation_passed=evaluation, inputs_unchanged=stable)
    record['all_passed'] = shacl and record['tests_success'] and evaluation and stable
    out.write_text(json.dumps(record,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(record,indent=2))
    return 0 if record['all_passed'] else 1
if __name__=='__main__': raise SystemExit(main())
