"""Round 3 guest workflows and adversarial browser-domain cases."""
import json
import os
import hashlib
import math
from pathlib import Path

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


def test_information_gain_matches_hand_calculated_partition_and_fallback(page):
    result = page.evaluate('''() => {
      const model=Clarifier.models[0];
      const q=Clarifier.information(model.states,'orders');
      const unknown=Clarifier.information(model.states,'not_in_model');
      return {q,unknown,zero:Clarifier.entropy([1,0])};
    }''')
    expected = -sum(p*math.log2(p) for p in [.45,.2,.35])
    assert result['q']['bits'] == pytest.approx(expected)
    assert sum(p['p'] for p in result['q']['probabilities']) == pytest.approx(1)
    assert result['q']['before'] - result['q']['expected'] == pytest.approx(expected)
    assert result['unknown'] is None and result['zero'] == 0


def scenario(page, key, choice, review=True):
    row = page.locator(f'#questions [data-key={key}]')
    if not row.is_visible():
        page.locator('#moreQuestions > summary').click()
    row.get_by_label('Scenario answer for '+key, exact=True).select_option(choice)
    row.get_by_role('button', name='Record scenario answer', exact=True).click()
    if review:
        decision=page.locator('#scenarioDecisions .scenario-decision').filter(has=page.locator('strong',has_text=key.replace('_',' ')))
        decision.get_by_role('button',name='Review scenario decision',exact=True).click()


def test_probabilistic_clarification_review_recomputes_branch_without_approval(page):
    analyse(page, 'Build a product catalogue.')
    original = state(page)['analysisSource']
    nav(page, 'clarify')
    expect(page.locator('#questions > .edit-row').first).to_have_attribute('data-key','orders')
    expect(page.locator('#questions').first).to_contain_text('assumed information gain')
    scenario(page,'orders','checkout',review=False)
    assert not any(r['key']=='payment' for r in state(page)['requirements'])
    assert not state(page)['versions'] and state(page)['quote'] is None
    page.locator('#scenarioDecisions').get_by_role('button',name='Review scenario decision',exact=True).click()
    data=state(page)
    assert any(r['key']=='payment' and r['status']=='Missing' for r in data['requirements'])
    assert next(r for r in data['requirements'] if r['key']=='orders')['status']=='Unclear'
    assert data['analysisSource']==original and not data['versions'] and data['base']==30000
    scenario(page,'payment','manual')
    assert not any(r['key'] in ('payment_provider','refunds') for r in state(page)['requirements'])
    page.reload()
    assert state(page)['clarification']['reviewed']['payment']['choice']=='manual'
    assert not state(page)['versions']
    assert page.evaluate('(key)=>EvidenceChain.verify(JSON.parse(localStorage.getItem(key))).ok',KEY)


def test_undecided_fallback_override_and_answer_history_survive_reload(page):
    analyse(page,'Build a product catalogue.')
    nav(page,'clarify')
    scenario(page,'orders','undecided')
    expect(page.locator('#questions [data-key=orders]')).to_be_visible()
    assert not any(r['key']=='payment' for r in state(page)['requirements'])
    page.locator('#clarificationMode').select_option('deterministic')
    expect(page.locator('#questions')).not_to_contain_text('bits · assumed information gain')
    row=page.locator('#questions [data-key=orders]')
    row.get_by_role('button',name='Defer question',exact=True).click()
    assert 'orders' in state(page)['clarification']['deferred']
    row=page.locator('#questions [data-key=orders]')
    if not row.is_visible(): page.locator('#moreQuestions > summary').click()
    row.get_by_role('button',name='Ask this next',exact=True).click()
    expect(page.locator('#questions > .edit-row').first).to_have_attribute('data-key','orders')
    scenario(page,'orders','browse')
    data=state(page)
    answers=next(r for r in data['requirements'] if r['key']=='orders')['answer_evidence']
    assert [a['text'] for a in answers]==['Other / undecided','Browse only']
    assert len({a['id'] for a in answers})==2
    assert not any(r['key'] in ('payment','cart','fulfilment') for r in data['requirements'])
    page.reload()
    assert state(page)['clarification']['mode']=='deterministic'
    assert state(page)['clarification']['reviewed']['orders']['choice']=='browse'


def test_invalid_priors_conflicts_and_unknown_domain_have_honest_fallback(page):
    analyse(page,'Build a product catalogue. No login. Add login.')
    result=page.evaluate('''key=>{
      const s=JSON.parse(localStorage.getItem(key));
      const models=structuredClone(Clarifier.models); models[0].states[0].p=NaN;
      const plan=Clarifier.plan(s,models);
      return {q:plan.questions.map(q=>({key:q.key,info:q.information,ranking:q.ranking})),models:plan.models};
    }''',KEY)
    assert result['q'][0]['key']=='auth'
    assert all(q['info'] is None for q in result['q'])
    assert 'fallback' in result['models'][0]['reason']
    # Conditional/modal unknown mappings are never resolved by priors.
    assert all(r['status']=='Unclear' for r in state(page)['requirements'] if r['key']=='auth')
    page.once('dialog',lambda dialog:dialog.accept())
    analyse(page,'Maybe build an interstellar music engine.')
    nav(page,'clarify')
    expect(page.locator('#priorModels')).to_contain_text('No probability model')
    assert not state(page)['versions']


def test_project_separated_clarification_checklist_evaluation(page):
    cases=json.loads((Path(__file__).parent/'fixtures/round3_clarification_projects.json').read_text())
    results=page.evaluate('''cases => cases.map(c=>{
      const model=Clarifier.models.find(m=>m.root===c.root);
      const s={requirements:[{key:c.root,title:c.root,status:'Confirmed',excluded:false}],analysis:{questions:[],graph:{nodes:[],edges:[]},knowledge:{}},
        clarification:{mode:'expert',responses:{},reviewed:{},deferred:[],override:''}};
      const asked=[];
      for(let i=0;i<20;i++) {
        Clarifier.sync(s); const q=Clarifier.plan(s).questions[0]; if(!q)break;
        asked.push(q.key); s.clarification.reviewed[q.key]={choice:c.answers[q.key]||'resolved'};
      }
      return {id:c.id, adaptive:asked, checklist:Object.keys(model.questions), missed:c.critical.filter(k=>!asked.includes(k)),
        irrelevant:asked.filter(k=>!c.critical.includes(k)), coverage:c.critical.filter(k=>asked.includes(k)).length+'/'+c.critical.length};
    })''',cases)
    assert len({r['id'] for r in results})==8
    assert all(not r['missed'] and not r['irrelevant'] for r in results)
    assert sum(len(r['adaptive']) for r in results) < sum(len(r['checklist']) for r in results)
    (Path(__file__).resolve().parents[1]/'test-results/clarification-evaluation.json').write_text(json.dumps(results,indent=2))


def test_reopened_parent_archives_child_answers_without_constraining_new_branch(page):
    analyse(page,'Build a product catalogue.')
    nav(page,'clarify')
    scenario(page,'orders','checkout')
    scenario(page,'payment','manual')
    parent=page.locator('#scenarioDecisions .scenario-decision').filter(has=page.locator('strong',has_text='orders:'))
    parent.get_by_role('button',name='Reopen planning decision',exact=True).click()
    scenario(page,'orders','browse')
    data=state(page)
    assert any(r['key']=='payment' and r['answer_evidence'] for r in data['requirements'])
    assert not page.locator('#questions [data-key=payment]').count()
    result=page.evaluate('(key)=>Clarifier.plan(JSON.parse(localStorage.getItem(key))).models[0]',KEY)
    assert result['valid'] and result['states'][0]['id']=='browse' and len(result['states'])==1
    assert not data['versions']
