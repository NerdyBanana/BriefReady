"""Verified guest import: preview/refusal never mutate the current workspace."""
import json
import os
from pathlib import Path

import pytest
from playwright.sync_api import expect
from test_browser import server, browser, context, page, baseline, nav, state, KEY, compare_sample, price_sample

pytestmark=[pytest.mark.e2e,pytest.mark.skipif(os.getenv('BRIEFREADY_E2E')!='1',reason='Set BRIEFREADY_E2E=1')]


def choose(page,data):
    nav(page,'history')
    content=data if isinstance(data,str) else json.dumps(data,ensure_ascii=False)
    page.locator('#importFile').set_input_files({'name':'saved.json','mimeType':'application/json','buffer':content.encode()})
    expect(page.locator('#importPreview')).to_be_visible()
    expect(page.locator('#importResult')).not_to_be_empty()


def replace(page,accept=True):
    page.once('dialog',lambda d:d.accept() if accept else d.dismiss())
    page.locator('#replaceImport').click()


def test_import_export_clear_roundtrip_preserves_head_approvals_and_proposed_totals(page):
    baseline(page);compare_sample(page);price_sample(page);nav(page,'history')
    original=state(page)
    with page.expect_download() as info:page.locator('#export').click()
    exported=info.value.path().read_text()
    page.once('dialog',lambda d:d.accept());page.locator('#reset').click()
    expect(page.locator('#request')).to_have_value('')
    nav(page,'history');page.locator('#expectedHead').fill(original['integrity']['head'])
    choose(page,exported)
    expect(page.locator('#importResult')).to_contain_text('VALID')
    expect(page.locator('#importSummary')).to_contain_text(original['integrity']['head'])
    assert state(page) is None
    # No inference/pricing request is part of import.
    page.route('**/api/**',lambda route:route.abort())
    replace(page)
    assert state(page)==original
    assert state(page)['quote']['proposed']=='46000.00' and len(state(page)['versions'])==1
    page.reload()
    assert state(page)==original


def test_import_backup_cancel_and_dismiss_leave_current_workspace_untouched(page):
    baseline(page);original=state(page)
    nav(page,'analysis');page.locator('#project').fill('Current workspace');current=state(page)
    choose(page,original)
    expect(page.locator('#replaceImport')).to_be_enabled()
    with page.expect_download() as info:page.locator('#backupBeforeImport').click()
    assert json.loads(info.value.path().read_text())==current
    replace(page,False);assert state(page)==current
    page.locator('#cancelImport').click();expect(page.locator('#importPreview')).to_be_hidden()
    assert state(page)==current


@pytest.mark.parametrize('attack',['event','schema','extra','nested_extra','historic_extra'])
def test_broken_unknown_or_extra_payloads_are_readonly(page,attack):
    baseline(page);before=state(page)
    damaged=page.evaluate('''([key,kind])=>{
      const prior=JSON.parse(localStorage.getItem(key)),s=structuredClone(prior);
      if(kind==='event')s.integrity.events[0].payload.kind='forged';
      if(kind==='schema')s.integrity.schema=99;
      if(kind==='extra'){s.unexpected=true;EvidenceChain.append(s,prior);}
      if(kind==='nested_extra'){s.requirements[0].unexpected=true;EvidenceChain.append(s,prior);}
      if(kind==='historic_extra'){s.unexpected=true;EvidenceChain.append(s,prior);const mid=structuredClone(s);delete s.unexpected;EvidenceChain.append(s,mid);}
      return s;
    }''',[KEY,attack])
    choose(page,damaged)
    expect(page.locator('#importResult')).to_contain_text('REFUSED')
    if attack=='event':expect(page.locator('#importResult')).to_contain_text('Event 1')
    expect(page.locator('#replaceImport')).to_be_disabled()
    page.locator('#importPreview details > summary').click()
    expect(page.locator('#importInspection')).not_to_be_empty()
    assert state(page)==before


def test_import_truncation_checkpoint_and_unanchored_limit(page):
    baseline(page);before=state(page)
    truncated=page.evaluate('''key=>{
      const s=JSON.parse(localStorage.getItem(key));s.integrity.events.pop();s.integrity.head=s.integrity.events.at(-1).hash;
      const values={};for(const e of s.integrity.events)for(const [k,v]of Object.entries(e.payload.patch)){if(v===null)delete values[k];else values[k]=JSON.parse(v);}
      for(const k of Object.keys(s))if(k!=='integrity')delete s[k];Object.assign(s,values);return s;
    }''',KEY)
    nav(page,'history');page.locator('#expectedHead').fill(before['integrity']['head'])
    choose(page,truncated)
    expect(page.locator('#importResult')).to_contain_text('External checkpoint is absent')
    expect(page.locator('#replaceImport')).to_be_disabled()
    page.locator('#expectedHead').fill('')
    expect(page.locator('#importResult')).to_contain_text('cannot be ruled out')
    expect(page.locator('#replaceImport')).to_be_enabled()
    assert state(page)==before


def test_older_unchained_export_requires_optin_and_migrates_without_new_approval(page):
    baseline(page);before=state(page);legacy=json.loads(json.dumps(before))
    for key in ('integrity','identity','sources','clarification'):legacy.pop(key,None)
    choose(page,legacy)
    expect(page.locator('#importResult')).to_contain_text('UNVERIFIED LEGACY')
    expect(page.locator('#replaceImport')).to_be_disabled()
    assert state(page)==before
    page.locator('#allowLegacyImport').check();replace(page)
    imported=state(page)
    assert len(imported['integrity']['events'])==1
    assert imported['integrity']['events'][0]['payload']['kind']=='legacy.imported'
    assert imported['versions']==before['versions'] and imported['base']==before['base']
    assert page.evaluate('(key)=>EvidenceChain.verify(JSON.parse(localStorage.getItem(key))).ok',KEY)


@pytest.mark.parametrize('content',['{bad','{"base":NaN}','{"base":1e999}','{"project":"a","project":"b"}','{"constructor":{}}'],ids=['syntax','nan','overflow','duplicate','unsafe'])
def test_malformed_nonfinite_duplicate_and_unsafe_json_refused(page,content):
    baseline(page);before=state(page);choose(page,content)
    expect(page.locator('#importResult')).to_contain_text('REFUSED')
    expect(page.locator('#replaceImport')).to_be_disabled();assert state(page)==before


def test_oversized_file_refused_before_reading_or_loading(page):
    baseline(page);before=state(page);choose(page,' '* (10*1024*1024+1))
    expect(page.locator('#importResult')).to_contain_text('10 MiB')
    expect(page.locator('#replaceImport')).to_be_disabled();assert state(page)==before


@pytest.mark.parametrize('concurrent',['same_tab','other_tab','quota'])
def test_import_cannot_overwrite_newer_state_or_apply_after_failed_save(page,context,server,concurrent):
    baseline(page);before=state(page);choose(page,before)
    if concurrent=='same_tab':
        nav(page,'analysis');page.locator('#project').fill('Newer state');nav(page,'history')
    elif concurrent=='other_tab':
        other=context.new_page();other.goto(server+'/#analysis');other.locator('#project').fill('Newer state')
        expect(page.locator('#error')).to_contain_text('changed in another tab')
    else:page.evaluate("()=>{Storage.prototype.setItem=()=>{throw new DOMException('Full','QuotaExceededError')};}")
    saved=state(page)
    if concurrent=='quota':replace(page)
    else:page.locator('#replaceImport').click()
    expect(page.locator('#error')).to_contain_text('refused')
    assert state(page)==saved


def test_optional_field_vectors_absent_present_null_are_distinct(page):
    vectors=json.loads((Path(__file__).parent/'fixtures/integrity_optional_vectors.json').read_text())
    values=page.evaluate('''vectors=>vectors.map(v=>({canonical:EvidenceChain.canonical(v.value),hash:EvidenceChain.digest(v.value)}))''',vectors)
    for v,result in zip(vectors,values):assert result=={'canonical':v['canonical'],'hash':v['sha256']}
    assert len({x['hash'] for x in values})==3
