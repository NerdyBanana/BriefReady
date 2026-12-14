"""Execute the offline package, retaining manifest/source isolation checks."""
import json
import os
from pathlib import Path
import subprocess
import sys

import pytest

ROOT=Path(__file__).resolve().parents[2]


@pytest.mark.e2e
@pytest.mark.skipif(os.getenv('BRIEFREADY_E2E')!='1',reason='Set BRIEFREADY_E2E=1 for installed Chromium')
def test_evaluation_script_completes_with_disjoint_project_splits(tmp_path):
    manifest=json.loads((ROOT/'evaluation/manifest.json').read_text())
    dev=set(manifest['development']);held=set(manifest['held_out'])
    assert dev and held and dev.isdisjoint(held)
    assert len(dev|held)>=24
    assert {p.relative_to(ROOT/'evaluation').as_posix() for p in (ROOT/'evaluation/cases').glob('*.json')}==dev|held
    cases=[json.loads((ROOT/'evaluation'/p).read_text()) for p in dev|held]
    assert len({c['project_id'] for c in cases})==len(cases)
    assert len({c['concept'] for c in cases if c['root']=='other' and c['concept']!='unspecified'})>=4
    assert {'vague','contradictory','nothing-stated','already-detailed'} <= {c['difficulty'] for c in cases}
    assert all(c['labels']['by'] and set(c['labels']['rationale'])==set(c['critical']) for c in cases)
    completed=subprocess.run([sys.executable,str(ROOT/'evaluation/run_eval.py'),'--output-dir',str(tmp_path)],
        cwd=ROOT,env={**os.environ,'GEMINI_API_KEY':'fake-sentinel-must-be-cleared'},capture_output=True,text=True,timeout=90)
    assert completed.returncode==0,completed.stdout+completed.stderr
    result=json.loads((tmp_path/'results.json').read_text())
    assert result['network_requests']==0 and result['provider_calls']==0
    assert result['summary']['development']['cases']==len(dev)
    assert result['summary']['held_out']['cases']==len(held)
    assert len(result['cases'])==len(cases)
    assert 'What these numbers do not show' in (tmp_path/'RESULTS.md').read_text()
    # No requirement that new must win: regressions/misses are legitimate evaluation outcomes.
