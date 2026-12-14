"""Round 3 guest workflows and adversarial browser-domain cases."""
import json
import os
import hashlib

import pytest
from playwright.sync_api import expect
from test_browser import server, browser, context, page, analyse, nav, state, baseline, approve, KEY

pytestmark = [pytest.mark.e2e, pytest.mark.skipif(os.getenv('BRIEFREADY_E2E') != '1', reason='Set BRIEFREADY_E2E=1')]


def test_stable_identity_survives_review_removal_readdition_and_reload(page):
    baseline(page)
    original = next(r for r in state(page)['versions'][0]['requirements'] if r['key'] == 'contact')
    for text, classification in [('Remove contact form.', 'Included revision'), ('Add contact form.', 'Clarification')]:
        nav(page, 'scope')
        page.locator('#change').fill(text)
        page.locator('#compare').click()
        expect(page.locator('#changes .req')).to_have_count(1)
        assert state(page)['changes'][0]['rid'] == original['rid']
        page.locator('#changes select').select_option(classification)
        nav(page, 'price')
        page.locator('#calculate').click()
        expect(page.locator('#quote .quote')).to_be_visible()
        approve(page)
    page.reload()
    data = state(page)
    assert all(next(r for r in v['requirements'] if r['key'] == 'contact')['rid'] == original['rid'] for v in data['versions'])
    assert data['sources'][0]['text'] == data['analysisSource']
    assert data['versions'][0]['requirements'] == state(page)['versions'][0]['requirements']


def test_legacy_identity_migration_does_not_merge_different_custom_wording(page):
    result = page.evaluate('''() => {
      const row = (key, detail) => ({key, detail});
      const a = row('custom_a', 'Monthly report'), b = row('custom_b', 'Report every month');
      const s = {versions:[{requirements:[a]}], requirements:[row('custom_a','Reworded report'),b], changes:[], decisions:[]};
      Round3.identify(s); const first = JSON.stringify(s); Round3.identify(s);
      return {stable: first === JSON.stringify(s), same: a.rid === s.requirements[0].rid, separate: a.rid !== b.rid};
    }''')
    assert result == dict(stable=True, same=True, separate=True)


def test_code_point_highlight_preserves_emoji_combining_marks_and_html(page):
    text = '😀 e\u0301 <b>Build a website with a contact form.</b>'
    analyse(page, text)
    row = page.locator('#requirements .req').filter(has=page.locator('.line strong', has_text='Contact form')).first
    row.locator('summary').click()
    expect(row.locator('mark').first).to_have_text('contact form')
    assert row.locator('.source-highlight').first.text_content() == text
    assert row.locator('.source-highlight b').count() == 0
    assert page.evaluate("Round3.sourceParts('😀x', {start:1,end:2,quote:'x'})") == ['😀', 'x', '']
    assert page.evaluate("Round3.sourceParts('😀x', {start:0,end:1,quote:'x'})") is None


@pytest.mark.parametrize('text', ['', 'abc', '😀 e\u0301 ₹ 1.25', 'a' * 1000], ids=['empty', 'abc', 'unicode', 'multi-block'])
def test_sha256_vectors_match_independent_python_hashlib(page, text):
    assert page.evaluate('(x) => EvidenceChain.sha256(x)', text) == hashlib.sha256(text.encode('utf-8')).hexdigest()


def test_canonical_vectors_and_nonfinite_rejection(page):
    result = page.evaluate('''() => {
      const a = {z: '😀 é', a: [null,true,1,'1.25']};
      let rejected=0; for (const value of [NaN,Infinity,1.25,undefined]) {
        try {EvidenceChain.canonical(value);} catch {rejected++;}
      }
      return {canonical: EvidenceChain.canonical(a), hash: EvidenceChain.digest(a),
        same: EvidenceChain.digest(a) === EvidenceChain.digest({a:a.a,z:a.z}), rejected};
    }''')
    assert result['canonical'] == '{"a":[null,true,1,"1.25"],"z":"😀 é"}'
    assert result['hash'] == hashlib.sha256(result['canonical'].encode()).hexdigest()
    assert result['same'] and result['rejected'] == 4


@pytest.mark.parametrize('attack', ['alter', 'delete', 'reorder', 'truncate', 'rewrite', 'workspace', 'schema', 'malformed'])
def test_temporal_attacks_and_checkpoint_limits(page, attack):
    baseline(page)
    result = page.evaluate('''([key, attack]) => {
      const original = JSON.parse(localStorage.getItem(key)), checkpoint = original.integrity.head;
      const data = structuredClone(original), events = data.integrity.events;
      if (attack==='alter') events[0].payload.kind='forged.approval';
      if (attack==='delete') events.splice(0,1);
      if (attack==='reorder') [events[0],events[1]]=[events[1],events[0]];
      if (attack==='truncate') {
        events.pop(); data.integrity.head=events.at(-1).hash;
        const values={}; for (const e of events) for (const [k,v] of Object.entries(e.payload.patch)) {
          if (v===null) delete values[k]; else values[k]=JSON.parse(v);
        }
        for (const k of Object.keys(data)) if(k!=='integrity') delete data[k];
        Object.assign(data,values);
      }
      if (attack==='rewrite') {delete data.integrity; data.project='Rewritten'; EvidenceChain.append(data,null);}
      if (attack==='workspace') data.versions[0].price=1;
      if (attack==='schema') events[0].payload.schema=999;
      if (attack==='malformed') data.integrity.events=[null];
      return {local: EvidenceChain.verify(data), anchored: EvidenceChain.verify(data,checkpoint),
        original: EvidenceChain.verify(original, checkpoint)};
    }''', [KEY, attack])
    assert result['original']['ok'] and result['original']['anchored']
    assert not result['anchored']['ok']
    if attack in ('truncate', 'rewrite'):
        assert result['local']['ok'] and not result['local']['anchored']
        assert 'cannot be ruled out' in result['local']['reason']
    else:
        assert not result['local']['ok']
    if attack in ('alter', 'delete', 'reorder', 'schema', 'malformed'):
        assert result['local']['first_broken'] == 1


def test_temporal_ui_export_checkpoint_lineage_and_readonly_verification(page):
    analyse(page, 'Build a website with a contact form.')
    nav(page, 'clarify')
    page.get_by_label('Answer: What is the agreed budget?', exact=True).fill('INR 30000')
    page.locator('#apply').click()
    page.get_by_label('Budget status', exact=True).select_option('Confirmed')
    page.locator('#reviewed').check()
    page.locator('#baseline').click()
    nav(page, 'history')
    expect(page.locator('#integrityStatus')).to_contain_text('Local chain consistent')
    data = state(page)
    kinds = [e['payload']['kind'] for e in data['integrity']['events']]
    assert all(k in kinds for k in ('source.observed', 'answer.recorded', 'requirement.reviewed', 'baseline.recorded'))
    page.locator('#copyHead').click()
    head = page.evaluate('navigator.clipboard.readText()')
    page.locator('#expectedHead').fill(head)
    page.locator('#verifyChain').click()
    expect(page.locator('#verificationResult')).to_contain_text('PASS')
    assert page.locator('#expectedHead').input_value() not in json.dumps({k:v for k,v in state(page).items() if k!='integrity'})
    with page.expect_download() as info:
        page.locator('#export').click()
    exported = json.loads(info.value.path().read_text())
    assert exported['integrity']['head'] == head
    exported['project'] = 'tampered'
    before = state(page)
    page.locator('#verifyFile').set_input_files({'name':'damaged.json','mimeType':'application/json','buffer':json.dumps(exported).encode()})
    expect(page.locator('#verificationResult')).to_contain_text('FILE FAIL')
    assert state(page) == before
    page.reload()
    expect(page.locator('#integrityStatus')).to_contain_text('Local chain consistent')


def test_integrity_failure_blocks_edits_and_preserves_damaged_export(page):
    baseline(page)
    page.evaluate('''key => {const data=JSON.parse(localStorage.getItem(key)); data.versions[0].price=1;
      localStorage.setItem(key,JSON.stringify(data));}''', KEY)
    page.reload()
    expect(page.locator('#error')).to_contain_text('Integrity check failed')
    nav(page, 'analysis')
    page.locator('#project').fill('Must not persist')
    assert state(page)['project'] != 'Must not persist'
    assert state(page)['versions'][0]['price'] == 1
    nav(page, 'history')
    expect(page.locator('#integrityStatus')).to_contain_text('differs')


def test_legacy_migration_preserves_history_and_labels_unverified_past(page):
    baseline(page)
    original = state(page)['versions']
    page.evaluate('''key => {const data=JSON.parse(localStorage.getItem(key)); delete data.integrity;
      delete data.identity; for(const r of data.requirements) delete r.rid;
      localStorage.setItem(key,JSON.stringify(data));}''', KEY)
    page.reload()
    expect(page.locator('#error')).to_contain_text('Legacy workspace migrated')
    data = state(page)
    assert data['versions'] == original
    assert len(data['integrity']['events']) == 1
    assert data['integrity']['events'][0]['payload']['kind'] == 'legacy.imported'
    assert page.evaluate('(key) => EvidenceChain.verify(JSON.parse(localStorage.getItem(key))).ok', KEY)


def test_failed_persistence_cannot_create_a_baseline_in_memory(page):
    analyse(page, 'Build a website.')
    before = state(page)
    page.evaluate("() => {Storage.prototype.setItem = () => {throw new DOMException('Full', 'QuotaExceededError')};}")
    nav(page, 'brief')
    page.locator('#reviewed').check()
    page.locator('#baseline').click()
    expect(page.locator('#error')).to_contain_text('could not be saved')
    assert state(page) == before
    nav(page, 'history')
    expect(page.locator('#versions')).to_contain_text('No approved versions')
    expect(page.locator('#integrityStatus')).to_contain_text('Local chain consistent')
