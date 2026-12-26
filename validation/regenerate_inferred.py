"""Regenerate the candidate using the documented positive SWRL subset."""
from materialize_rules import materialize,TARGET
if __name__=='__main__':
    g=materialize()
    g.serialize(TARGET,format='turtle')
    print(f'Materialised {len(g)} triples; run check_hermit.py for independent OWL consistency and rule cross-check.')
