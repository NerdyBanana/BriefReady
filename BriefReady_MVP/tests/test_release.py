"""Release contract, local smoke checker and redacted secret detection."""
import importlib.util
import io
import json
from pathlib import Path
import subprocess
import sys
from importlib import metadata

import pytest
import yaml
from fastapi.testclient import TestClient
from app import app
from test_browser import server

ROOT=Path(__file__).resolve().parents[2]


def module(name):
    spec=importlib.util.spec_from_file_location(name,ROOT/'tools'/f'{name}.py')
    result=importlib.util.module_from_spec(spec);spec.loader.exec_module(result);return result


class Response(io.BytesIO):
    status=200


@pytest.mark.parametrize('failure',[None,'health','version','analysis','provider','unavailable'])
def test_status_checker_failure_exit_and_explicit_provider_off(failure,monkeypatch,capsys):
    status=module('final_phase_status');calls=[]
    def opener(req,timeout):
        calls.append(req)
        assert timeout==75
        if failure=='unavailable':raise OSError('Do not echo raw connection details')
        if req.full_url.endswith('/health'):data={'status':'broken' if failure=='health' else 'ok'}
        elif req.full_url.endswith('/openapi.json'):data={'info':{'version':'0.4.0' if failure=='version' else status.VERSION}}
        else:
            assert json.loads(req.data)=={'text':status.TEXT,'use_ai':False}
            data={'ai':{'status':'success' if failure=='provider' else 'not_requested'},'requirements':[
                {'key':'website','quote':'fabricated' if failure=='analysis' else 'website'}]}
        return Response(json.dumps(data).encode())
    results=status.check('http://127.0.0.1:9999/',opener=opener)
    assert len(calls)==3 and len(results)==3
    assert all(ok for _,ok in results)==(failure is None)
    monkeypatch.setattr(status,'check',lambda *args:results)
    assert status.main(['http://127.0.0.1:9999'])==(0 if failure is None else 1)
    output=capsys.readouterr().out
    assert output.count('PASS ')+output.count('FAIL ')==3


def test_status_cli_reports_fail_without_echoing_credentials(capsys):
    status=module('final_phase_status')
    assert status.main(['https://private:credential@example.test'])==1
    output=capsys.readouterr().out
    assert output.startswith('FAIL URL') and 'credential@' not in output and 'private' not in output


def test_release_metadata_dependency_pins_and_deployment_paths():
    assert TestClient(app).get('/openapi.json').json()['info']['version']=='0.5.1'
    app_root=ROOT/'BriefReady_MVP'
    for filename in ['requirements.txt','requirements-dev.txt']:
        for line in (app_root/filename).read_text().splitlines():
            if not line or line.startswith('-r '):continue
            package,version=line.split('==');assert metadata.version(package)==version
    native=yaml.safe_load((ROOT/'render.yaml').read_text())['services'][0]
    nested=yaml.safe_load((app_root/'render.yaml').read_text())['services'][0]
    assert native.pop('rootDir')=='BriefReady_MVP' and native==nested
    assert native['buildCommand']=='pip install -r requirements.txt'
    assert native['startCommand']=='uvicorn app:app --host 0.0.0.0 --port $PORT'
    assert native['healthCheckPath']=='/health' and (app_root/'app.py').is_file()
    docker=(app_root/'Dockerfile').read_text()
    assert 'FROM python:3.11.14-slim' in docker
    assert 'COPY app.py .' in docker and 'COPY static ./static' in docker
    assert 'pip install --no-cache-dir -r requirements.txt' in docker
    ci=yaml.safe_load((ROOT/'.github/workflows/ci.yml').read_text())
    assert ci['jobs']['tests']['defaults']['run']['working-directory']=='BriefReady_MVP'
    steps=ci['jobs']['tests']['steps']
    assert any(s.get('env',{}).get('BRIEFREADY_E2E')=='1' for s in steps)
    assert any('pip install -r requirements-dev.txt'==s.get('run') for s in steps)
    assert any('docker build -t briefready-test BriefReady_MVP'==s.get('run') for s in ci['jobs']['docker']['steps'])
    for asset in ['clarification.js','integrity.js','drift.js','round3-views.js','round3-views.css','service-notice.js','workspace-import.js']:
        assert (app_root/'static'/asset).is_file() and asset in (app_root/'static/index.html').read_text()


def test_secret_patterns_detect_history_payload_without_printing_values(capsys):
    scanner=module('scan_secrets')
    secret='AIza'+'x'*35
    assert scanner.detect(('removed_history_file='+secret).encode())==['Google API key']
    assert scanner.detect(b'GEMINI_API_KEY="YOUR_GEMINI_API_KEY"')==[]
    assignment=('password='+json.dumps('unusual'+'credentialvalue')).encode()
    assert scanner.detect(assignment)==['credential assignment']
    assert secret not in capsys.readouterr().out


def test_secret_scan_finds_deleted_history_file_and_ignores_private_env(tmp_path):
    def git(*args):
        return subprocess.run(['git','-c','commit.gpgsign=false','-c','user.name=Release test',
                               '-c','user.email=release-test@example.invalid',*args],cwd=tmp_path,check=True,capture_output=True)
    git('init','--quiet')
    (tmp_path/'.gitignore').write_text('.env\n.env.*\n!.env.example\n')
    (tmp_path/'retired.txt').write_text('AIza'+'x'*35)
    git('add','.');git('commit','--quiet','-m','fixture')
    (tmp_path/'retired.txt').unlink();git('add','-u');git('commit','--quiet','-m','remove fixture')
    (tmp_path/'.env').write_text('private data must stay ignored')
    files,objects,findings=module('scan_secrets').scan(tmp_path)
    assert files==1 and objects>1
    assert findings==[('history:retired.txt','Google API key')]


@pytest.mark.e2e
@pytest.mark.skipif(__import__('os').getenv('BRIEFREADY_E2E')!='1',reason='Set BRIEFREADY_E2E=1')
def test_one_command_status_checker_against_local_service(server):
    result=subprocess.run([sys.executable,str(ROOT/'tools/final_phase_status.py'),server],capture_output=True,text=True,timeout=30)
    assert result.returncode==0,result.stdout
    assert result.stdout.count('PASS ')==3 and 'FAIL' not in result.stdout
