"""Version and provenance helpers for locally generated results."""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
VERSION = '0.3.0-rc2'
INFERRED = ROOT / 'kali_linux_tool_recommendation_inferred.owl'
SOURCE = ROOT / 'kali_linux_tool_recommendation_ontology.owl'

def sha256(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def candidate_fingerprint(root=ROOT):
    """Hash relevant code, ontology, rubric/relationship data and test inputs.
    Generated evidence is deliberately excluded.
    """
    files = [root / n for n in ('app.py','ontology_engine.py','evaluate_engine.py',
            'release_info.py','requirements.txt','requirements-reasoner.txt',
            SOURCE.name, INFERRED.name)]
    for directory, extensions in [('validation', {'.py','.ttl','.csv'}), ('tests',{'.py'}),
                                  ('queries',{'.rq'}), ('benchmarks',{'.csv'})]:
        files.extend(p for p in (root/directory).glob('*') if p.suffix in extensions)
    h = hashlib.sha256()
    for p in sorted(set(files)):
        h.update(str(p.relative_to(root)).encode() + b'\0')
        h.update(bytes.fromhex(sha256(p)))
    return h.hexdigest()

def provenance():
    return dict(release=VERSION, ontology_sha256=sha256(INFERRED),
                source_ontology_sha256=sha256(SOURCE), candidate_sha256=candidate_fingerprint())

def read_verified_result(path, expected=None):
    """Reject missing, corrupted or stale results instead of displaying them as current."""
    try:
        data = json.loads(path.read_text(encoding='utf-8'))
        if not isinstance(data, dict):
            return None
        expected = provenance() if expected is None else expected
        if any(data.get(key) != value for key, value in expected.items()):
            return None
        return data
    except (OSError, ValueError, TypeError):
        return None
