"""Round 3 guest workflows and adversarial browser-domain cases."""
import json
import os
import hashlib
import math
from pathlib import Path

import pytest
from playwright.sync_api import expect
from test_browser import server, browser, context, page, analyse, nav, state, baseline, approve, KEY
from app import build_analysis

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
      let rejected=0; for (const value of [NaN,Infinity,1.25,undefined,new Date()]) {
        try {EvidenceChain.canonical(value);} catch {rejected++;}
      }
      return {canonical: EvidenceChain.canonical(a), hash: EvidenceChain.digest(a),
        same: EvidenceChain.digest(a) === EvidenceChain.digest({a:a.a,z:a.z}), rejected};
    }''')
    assert result['canonical'] == '{"a":[null,true,1,"1.25"],"z":"😀 é"}'
    assert result['hash'] == hashlib.sha256(result['canonical'].encode()).hexdigest()
    assert result['same'] and result['rejected'] == 5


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
    links=[link for e in data['integrity']['events'] for link in e['payload'].get('links',[])]
    assert {'observes','supports','records_answer','informs','reviews','records_approval','state_of'} <= {link['type'] for link in links}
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


def test_failed_legacy_migration_reports_temporary_state_and_preserves_original(page):
    baseline(page)
    raw=page.evaluate('''key=>{const s=JSON.parse(localStorage.getItem(key));delete s.integrity;
      const raw=JSON.stringify(s);localStorage.setItem(key,raw);return raw;}''',KEY)
    page.add_init_script('''(()=>{const original=Storage.prototype.setItem;Storage.prototype.setItem=function(key,value){
      if(key==='briefready-mvp-v1')throw new DOMException('Full','QuotaExceededError');return original.call(this,key,value);};})();''')
    page.reload()
    expect(page.locator('#error')).to_contain_text('could not be persisted')
    assert page.evaluate('(key)=>localStorage.getItem(key)',KEY)==raw
    nav(page,'history')
    with page.expect_download() as info:page.locator('#export').click()
    assert json.loads(info.value.path().read_text())['versions']==json.loads(raw)['versions']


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
    assert next(n for n in state(page)['analysis']['graph']['nodes'] if n['id']=='orders')['status']=='Unclear'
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
    for case in cases:case['analysis']=build_analysis('Build a product catalogue.' if case['root']=='catalogue' else 'Build a booking system.')
    page.evaluate('() => {'+(Path(__file__).parent/'fixtures/round2_rebuild_reference.js').read_text()+'}')
    results=page.evaluate('''cases => cases.map(c=>{
      const model=Clarifier.models.find(m=>m.root===c.root);
      const s={requirements:structuredClone(c.analysis.requirements),analysis:structuredClone(c.analysis),
        clarification:{mode:'expert',responses:{},reviewed:{},deferred:[],override:''}};
      const asked=[];
      for(let i=0;i<20;i++) {
        Clarifier.sync(s); const q=Clarifier.plan(s).questions.find(q=>Object.hasOwn(model.questions,q.key)); if(!q)break;
        asked.push(q.key); s.clarification.reviewed[q.key]={choice:c.answers[q.key]||'resolved'};
      }
      const old={requirements:structuredClone(c.analysis.requirements),analysis:structuredClone(c.analysis)},round2=[];
      for(let i=0;i<20;i++) {
        round2Reference(old);const q=old.analysis.questions.find(q=>Object.hasOwn(model.questions,q.key));if(!q)break;
        round2.push(q.key);const row=old.requirements.find(r=>r.key===q.key);
        row.status='Confirmed';row.detail=c.answers[q.key]||'Resolved for the fixture';row.origin='Recorded answer, manually reviewed';
        row.excluded=q.key==='orders'&&['browse','enquiry'].includes(c.answers.orders)||q.key==='payment'&&c.answers.payment==='manual';
      }
      return {id:c.id, adaptive:asked,round2,checklist:Object.keys(model.questions),missed:c.critical.filter(k=>!asked.includes(k)),
        round2_missed:c.critical.filter(k=>!round2.includes(k)),round2_irrelevant:round2.filter(k=>!c.critical.includes(k)),
        irrelevant:asked.filter(k=>!c.critical.includes(k)), coverage:c.critical.filter(k=>asked.includes(k)).length+'/'+c.critical.length};
    })''',cases)
    assert len({r['id'] for r in results})==8
    assert all(not r['missed'] for r in results)
    # Task 6 deliberately retains unresolved enquiry availability. Keep the
    # original labels unchanged and expose this extra prompt rather than hide it.
    assert {r['id']:r['irrelevant'] for r in results if r['irrelevant']} == {'salon-enquiry':['availability']}
    assert all(not r['round2_missed'] for r in results)
    assert sum(len(r['adaptive']) for r in results) < sum(len(r['round2']) for r in results)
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
    assert not any(n['id']=='payment' for n in data['analysis']['graph']['nodes'])
    assert not any(e['source']=='payment' or e['target']=='payment' for e in data['analysis']['graph']['edges'])
    result=page.evaluate('(key)=>Clarifier.plan(JSON.parse(localStorage.getItem(key))).models[0]',KEY)
    assert result['valid'] and result['states'][0]['id']=='browse' and len(result['states'])==1
    assert not data['versions']


def test_conditional_planner_preserves_explicit_source_payment_decisions(page):
    analyse(page,'Build a product catalogue with online payments.')
    data=state(page)
    keys={q['key'] for q in data['analysis']['questions']}
    assert {'orders','payment_provider','refunds'}<=keys
    assert next(r for r in data['requirements'] if r['key']=='orders')['status']=='Missing'
    assert any(r['key']=='payment' and r['quote'] for r in data['requirements'])
    assert any(e['source']=='payment' and e['target']=='payment_provider' for e in data['analysis']['graph']['edges'])
    assert not data['versions'] and data['quote'] is None


@pytest.mark.parametrize('case', ['reversal','readd','rename','duplicate','conflict','uncertain','missing','different_ids'])
def test_cumulative_identity_cases_are_unique_and_conservative(page,case):
    result=page.evaluate('''kind=>{
      const r=(rid,key,detail='Original')=>({rid,key,title:key,detail,status:'Confirmed',excluded:false});
      let before=[r('a','auth')],after=structuredClone(before);
      if(kind==='reversal'){before=[];after=[{...r('a','auth'),excluded:true}];}
      if(kind==='readd'){before=[{...r('a','auth'),excluded:true}];}
      if(kind==='rename')after[0].detail='Reviewed paraphrase';
      if(kind==='duplicate')after.push(structuredClone(after[0]));
      if(kind==='conflict')after.push({...after[0],excluded:true});
      if(kind==='uncertain')after[0].status='Unclear';
      if(kind==='missing')delete after[0].rid;
      if(kind==='different_ids')after[0].rid='b';
      const original=JSON.stringify({before,after});const delta=ScopeDrift.diff(before,after);
      return {delta,unchanged:original===JSON.stringify({before,after})};
    }''',case)
    counts=result['delta']['counts']
    assert result['unchanged']
    if case=='readd': assert counts['added']==1
    elif case=='rename': assert counts['modified']==1 and counts['added']==0
    elif case in ('conflict','uncertain','missing','different_ids'): assert counts['unresolved']>=1 and counts['added']==0 and counts['removed']==0
    else: assert sum(counts.values())==0


def test_pending_conflicts_defects_and_repeated_changes_do_not_mutate_approved_scope(page):
    result=page.evaluate('''()=>{
      const r={rid:'a',key:'auth',title:'Login',detail:'Login',status:'Confirmed',excluded:false};
      const base=[r],changes=[{...r,id:'c',classification:'Unclear',operation:'add'}];
      const unknown=ScopeDrift.project(base,changes);
      const defect=ScopeDrift.project(base,[{...changes[0],classification:'Defect correction',detail:'Broken login'}]);
      const repeated=ScopeDrift.project(base,[{...changes[0],classification:'Scope expansion'},{...changes[0],id:'d',classification:'Included revision'}]);
      return {unknown,defect,repeated,base};
    }''')
    for key in ('unknown','defect','repeated'):
        assert result[key]['requirements']==result['base']
    assert len(result['unknown']['unresolved'])==1 and len(result['repeated']['unresolved'])==1
    assert not result['defect']['unresolved']


def test_impact_paths_are_reproducible_cycle_safe_and_stop_at_exclusions(page):
    result=page.evaluate('''()=>{
      const row=(key,status='Confirmed',excluded=false)=>({rid:key,key,title:key,detail:key,status,excluded});
      const rows=[row('a'),row('b'),row('c'),row('d'),row('x','Confirmed',true),row('y','Missing')];
      const pack={dependencies:{a:[['c','a-c'],['b','a-b'],['x','a-x'],['y','a-y']],b:[['a','cycle'],['d','b-d']],c:[['d','c-d']],x:[['secret','excluded']],y:[['unknown','unresolved']]}};
      const edges=ScopeDrift.edgesFor(rows,pack),paths=ScopeDrift.paths('a',edges);
      return {paths,same:JSON.stringify(paths)===JSON.stringify(ScopeDrift.paths('a',[...edges].reverse()))};
    }''')
    assert result['same']
    paths=result['paths']
    assert {r['target'] for r in paths}=={'b','c','d','y'}
    assert next(r for r in paths if r['target']=='d')['path']==['a','b','d']
    assert all(len(r['path'])==len(set(r['path'])) for r in paths)
    assert next(r for r in paths if r['target']=='d')['basis']==['a-b','b-d']


def test_removed_dependency_uses_the_original_versioned_rule_pack(page):
    result=page.evaluate('''()=>{
      const row={rid:'a',key:'auth',title:'Login',detail:'Login',status:'Confirmed',excluded:false};
      const old={version:'old',dependencies:{auth:[['access','Old access decision']]}},next={version:'new',dependencies:{auth:[['wrong','New unrelated rule']]}};
      return ScopeDrift.evaluate({versions:[{version:'V1.0',requirements:[row],knowledge:old},
        {version:'V1.1',requirements:[{...row,excluded:true}],knowledge:next}],analysis:{knowledge:next},changes:[],change:'',comparedSource:''}).approvedImpact;
    }''')
    assert [e['target'] for e in result['effects']]==['access']
    assert result['effects'][0]['rule_version']=='old'


def test_approved_net_quantities_and_event_history_reconcile_without_effort_or_money(page):
    result=page.evaluate('''()=>{
      const row=n=>({rid:'pages',key:'pages',title:'Pages',detail:n+' pages',quantity:n,status:'Confirmed',excluded:false});
      const state={versions:[5,8,10].map((n,i)=>({version:'V1.'+i,price:30000,requirements:[row(n)],knowledge:{dependencies:{}}})),changes:[],change:'',comparedSource:''};
      const before=JSON.stringify(state),result=ScopeDrift.evaluate(state);return {result,unchanged:before===JSON.stringify(state)};
    }''')
    assert result['unchanged']
    result=result['result']
    assert result['approved']['counts']['modified']==1
    assert result['approved']['modified'][0]['quantity']==dict(before=5,after=10,change=5,unit='pages')
    assert [s['delta']['modified'][0]['quantity']['change'] for s in result['history']]==[3,2]
    assert result['pending']['counts']['modified']==0
    assert not any(k in json.dumps(result) for k in ['price','effort','amount'])


def test_scope_drift_ui_approval_reversal_readd_and_pending_isolation(page):
    baseline(page)
    initial_price=state(page)['versions'][0]['price']
    rid=None
    for i,(text,classification) in enumerate([('Add customer login.','Clarification'),('Remove customer login.','Included revision'),('Add customer login.','Clarification')]):
        nav(page,'scope');page.locator('#change').fill(text);page.locator('#compare').click()
        expect(page.locator('#changes .req')).to_have_count(1)
        page.locator('#changes select').select_option(classification)
        change=state(page)['changes'][0]
        rid=rid or change['rid'];assert change['rid']==rid
        before=state(page)['versions']
        expected='removed' if i==1 else 'added'
        expect(page.locator(f'#pendingDrift [data-count={expected}] strong')).to_have_text('1')
        page.locator('#pendingDrift .impact-paths > summary').click()
        effect=page.locator('#pendingDrift .impact-path').first
        effect.click();expect(effect).to_have_attribute('aria-expanded','true')
        expect(page.locator('#pendingDrift .impact-evidence').first).to_be_visible()
        assert state(page)['versions']==before and state(page)['quote'] is None
        nav(page,'price');page.locator('#calculate').click();expect(page.locator('#quote .quote')).to_be_visible();approve(page)
        assert state(page)['versions'][-1]['price']==initial_price
        expected_added='0' if i==1 else '1'
        expect(page.locator('#approvedDrift [data-count=added] strong')).to_have_text(expected_added)
    page.reload();nav(page,'history')
    expect(page.locator('#approvedDrift .drift-history > summary')).to_contain_text('3')
    assert len(state(page)['versions'])==4
    links=[link for e in state(page)['integrity']['events'] for link in e['payload'].get('links',[])]
    assert any(link['type']=='supersedes' and ':V1.1' in link['from'] and ':V1.0' in link['to'] for link in links)
    assert page.evaluate('(key)=>EvidenceChain.verify(JSON.parse(localStorage.getItem(key))).ok',KEY)


def test_ancestor_checkpoint_extensions_and_precise_broken_event_are_reported(page):
    baseline(page)
    result=page.evaluate('''key=>{
      const s=JSON.parse(localStorage.getItem(key)), ancestor=s.integrity.events[1].hash;
      const anchored=EvidenceChain.verify(s,ancestor),broken=structuredClone(s);broken.integrity.events[2].payload.kind='changed';
      const legacy=structuredClone(s);for(const event of legacy.integrity.events)delete event.payload.links;
      // Rehashing an export changes its external checkpoint, even for optional link removal.
      let prev='0'.repeat(64);for(const event of legacy.integrity.events){event.payload.prev=prev;event.hash=EvidenceChain.digest(event.payload);prev=event.hash;}legacy.integrity.head=prev;
      return {anchored,broken:EvidenceChain.verify(broken),rewritten:EvidenceChain.verify(legacy,s.integrity.head)};
    }''',KEY)
    assert result['anchored']['ok'] and result['anchored']['extends_checkpoint']
    assert result['broken']['first_broken']==3
    assert not result['rewritten']['ok']


def test_rejected_and_stale_requests_stay_outside_approved_drift(page):
    baseline(page)
    page.locator('#change').fill('Add customer login.');page.locator('#compare').click()
    expect(page.locator('#changes .req')).to_have_count(1)
    before=state(page)['versions']
    page.locator('#change').fill('Add customer login and an admin dashboard.')
    nav(page,'history');nav(page,'scope')
    expect(page.locator('#pendingDrift')).to_contain_text('stale')
    page.once('dialog',lambda dialog:dialog.accept())
    page.locator('#compare').click();expect(page.locator('#changes .req')).to_have_count(2)
    page.locator('#scope details').last.locator('summary').click()
    page.locator('#rejectionReason').fill('Deferred in this synthetic review.')
    page.once('dialog',lambda dialog:dialog.accept());page.locator('#rejectChange').click()
    assert state(page)['versions']==before
    expect(page.locator('#approvedDrift [data-count=added] strong')).to_have_text('0')


@pytest.mark.parametrize('field',['sources','identity','clarification','spans','knowledge','lineage'])
def test_corrupt_round3_data_preserves_raw_recovery_export_without_script_errors(page,field):
    analyse(page,'Build a product catalogue with a contact form.')
    damaged=page.evaluate('''([key,field])=>{
      const s=JSON.parse(localStorage.getItem(key));
      if(field==='sources')s.sources=[null];
      if(field==='identity')s.identity.keys=null;
      if(field==='clarification')s.clarification.reviewed=null;
      if(field==='spans')s.requirements[0].spans=[null];
      if(field==='knowledge')s.analysis.knowledge.dependencies={catalogue:{bad:true}};
      if(field==='lineage')s.integrity.events[0].payload.kind={toString:null};
      const raw=JSON.stringify(s);localStorage.setItem(key,raw);return raw;
    }''',[KEY,field])
    page.reload()
    expect(page.locator('#error')).to_be_visible()
    nav(page,'history')
    with page.expect_download() as info:page.locator('#export').click()
    assert info.value.path().read_text()==damaged
    assert page.evaluate('(key)=>localStorage.getItem(key)',KEY)==damaged


def test_round3_mobile_keyboard_and_reduced_motion_views(page):
    page.set_viewport_size({'width':375,'height':812})
    page.emulate_media(reduced_motion='reduce')
    analyse(page,'Build a product catalogue.')
    nav(page,'clarify')
    choice=page.get_by_label('Scenario answer for orders',exact=True)
    choice.focus();choice.select_option('checkout')
    button=page.locator('#questions [data-key=orders]').get_by_role('button',name='Record scenario answer',exact=True)
    button.focus();page.keyboard.press('Enter')
    page.locator('#scenarioDecisions').get_by_role('button',name='Review scenario decision',exact=True).click()
    for view in ('clarify','brief','scope','history'):
        nav(page,view)
        assert page.evaluate('document.documentElement.scrollWidth<=innerWidth'),view
    page.locator('#copyHead').focus();page.keyboard.press('Enter')
    assert len(page.evaluate('navigator.clipboard.readText()'))==64
    assert not state(page)['versions']
