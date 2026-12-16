"""Execute the offline package, retaining manifest/source isolation checks."""
import json
import importlib.util
import os
from pathlib import Path
import subprocess
import sys

import pytest

ROOT=Path(__file__).resolve().parents[2]


def test_original_results_hash_survives_git_newlines_but_rejects_changed_content():
    spec=importlib.util.spec_from_file_location('release_eval',ROOT/'evaluation/run_eval.py')
    runner=importlib.util.module_from_spec(spec);spec.loader.exec_module(runner)
    raw=(ROOT/'evaluation/results.json').read_bytes()
    expected=json.loads((ROOT/'evaluation/execution_record.json').read_text())['first_result_sha256']
    lf=raw.replace(b'\r\n',b'\n')
    assert runner.original_result_matches(lf,expected)
    assert runner.original_result_matches(lf.replace(b'\n',b'\r\n'),expected)
    assert not runner.original_result_matches(lf.replace(b'"schema": 1',b'"schema": 2',1),expected)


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
    regressions=[json.loads(p.read_text()) for p in (ROOT/'evaluation/cases_regression').glob('*.json')]
    assert len(regressions)>=3 and all(c['split']=='regression' for c in regressions)
    assert {c['project_id'] for c in cases}.isdisjoint(c['project_id'] for c in regressions)
    completed=subprocess.run([sys.executable,str(ROOT/'evaluation/run_eval.py'),'--output-dir',str(tmp_path)],
        cwd=ROOT,env={**os.environ,'GEMINI_API_KEY':'fake-sentinel-must-be-cleared'},capture_output=True,text=True,timeout=90)
    assert completed.returncode==0,completed.stdout+completed.stderr
    result=json.loads((tmp_path/'results.json').read_text())
    assert result['network_requests']==0 and result['provider_calls']==0
    assert result['summary']['development']['cases']==len(dev)
    assert result['summary']['held_out']['cases']==len(held)
    assert len(result['cases'])==len(cases)
    report=(tmp_path/'RESULTS.md').read_text()
    assert 'What these numbers do not show' in report
    assert 'no longer a clean test' in report and 'Before fix / after fix' in report
    assert '46 / 23 / 8' in report  # Original held-out new-arm counts remain visible.
    # No requirement that new must win: regressions/misses are legitimate evaluation outcomes.
