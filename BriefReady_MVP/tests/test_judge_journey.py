"""Real UI-only judge journey; engine output is observed, never fixture-forced."""
import json
import os

import pytest
from playwright.sync_api import expect
from test_browser import server, browser, context, page, nav, state, baseline, compare_sample, price_sample, KEY, RESULTS

GUIDE = 'briefready-judge-walkthrough-v1'
REQUEST = "Hi, I run a small clothing boutique in Bengaluru and want a modern website for it. I'm thinking about five pages: Home, Shop, About, Lookbook and Contact. The Shop page should have a product catalogue so customers can see our dresses, kurtas and accessories with photos and prices. I want a contact form so people can send enquiries, and the site must look good on mobile phones because most of our customers find us on Instagram. I'd also like customers to be able to get the clothes easily without visiting the shop. Make it feel premium, like the big fashion brands. My budget is around 30,000 rupees and I need it quickly, ideally before the festive season. I don't need a blog."
CHANGE = "Thanks, the draft looks good! Can you also add customer login so people can save favourites, a shopping cart with card payments, and change the main colour to deep green? We also need three more pages for press and events."
pytestmark = [pytest.mark.e2e, pytest.mark.skipif(os.getenv('BRIEFREADY_E2E') != '1', reason='Set BRIEFREADY_E2E=1')]


def start(page):
    page.goto(page.url.split('#')[0] + '#overview')
    page.locator('#guidedStart').click()
    expect(page.locator('#analysis')).to_be_visible()


def progress(page):
    return page.evaluate('(key)=>JSON.parse(localStorage.getItem(key))', GUIDE)


def visit(page, title):
    page.get_by_role('button', name='Take me there: ' + title, exact=True).filter(visible=True).click()


def test_guided_cta_exact_unsaved_text_no_business_actions(page):
    calls = []
    page.on('request', lambda req: calls.append(req.url) if '/api/' in req.url else None)
    start(page)
    expect(page.locator('#project')).to_have_value('Boutique Website')
    expect(page.locator('#request')).to_have_value(REQUEST)
    expect(page.locator('#useAI')).not_to_be_checked()
    assert state(page) is None
    page.locator('#expandWalkthrough').click()
    expect(page.locator('#judgeGuideSteps > li')).to_have_count(7)
    for title in ['Inspect evidence', 'Questions', 'Baseline', 'ScopeGuard', 'ScopePrice', 'History']:
        visit(page, title)
        expect(page.locator('#judgeGuideHint')).to_contain_text('Analyse the request first')
        if title == 'Questions': expect(page.locator('#questions')).to_be_focused()
    assert calls == [] and state(page) is None
    assert page.evaluate('s.versions.length===0 && s.quote===null && s.changes.length===0')
    expect(page.locator('#error')).to_be_empty()


def test_walkthrough_reload_hide_restart_never_writes_workspace(page):
    start(page)
    page.locator('#analyze').click()
    expect(page.locator('#requirements .req').first).to_be_visible()
    saved = page.evaluate('(key)=>localStorage.getItem(key)', KEY)
    assert progress(page)['completed'] == [0]
    page.locator('#expandWalkthrough').click()
    visit(page, 'History')
    page.locator('#hideWalkthrough').click()
    expect(page.locator('#judgeWalkthrough')).to_be_hidden()
    expected = progress(page)
    page.reload()
    assert progress(page) == expected
    expect(page.locator('#showWalkthrough')).to_be_visible()
    page.locator('#showWalkthrough').click()
    expect(page.locator('#judgeGuideProgress')).to_contain_text('Step 7 of 7')
    page.locator('#restartWalkthrough').click()
    expect(page.locator('#judgeGuideProgress')).to_have_text('Step 1 of 7 · 0 completed')
    assert page.evaluate('(key)=>localStorage.getItem(key)', KEY) == saved
    assert not any(k in state(page) for k in ['walkthrough', 'completed', 'judgeGuide'])
    assert page.evaluate('EvidenceChain.verify(s).ok')


def test_cancel_original_sample_keeps_current_walkthrough_and_workspace(page):
    start(page); page.locator('#analyze').click()
    expect(page.locator('#requirements .req').first).to_be_visible()
    saved, guide = state(page), progress(page)
    page.goto(page.url.split('#')[0] + '#overview')
    page.once('dialog', lambda d:d.dismiss()); page.locator('#originalSample').click()
    assert state(page) == saved and progress(page) == guide


def test_existing_sample_and_cancelled_guided_replacement_preserve_agreement(page):
    baseline(page)
    saved = state(page)
    assert saved['project'] == 'Clothing Store Website'
    assert saved['base'] == 30000 and saved['rates']['auth'] == 5000
    page.goto(page.url.split('#')[0] + '#overview')
    page.once('dialog', lambda d: d.dismiss())
    page.locator('#guidedStart').click()
    assert state(page) == saved
    assert page.evaluate('s.project') == saved['project']
    page.once('dialog', lambda d: d.accept())
    page.locator('#originalSample').click()
    expect(page.locator('#project')).to_have_value('Clothing Store Website')
    expect(page.locator('#request')).to_have_value(saved['request'])
    assert state(page)['rates'] == saved['rates']


def test_example_change_is_unsaved_and_cannot_approve_stale_quote(page):
    baseline(page); compare_sample(page); price_sample(page)
    saved = state(page)
    nav(page, 'scope')
    page.locator('#loadExampleChange').click()
    expect(page.locator('#change')).to_have_value(CHANGE)
    assert state(page) == saved
    nav(page, 'price')
    page.locator('#approveChange').click()
    expect(page.locator('#error')).to_contain_text('Calculate the current quotation first')
    assert state(page)['versions'] == saved['versions']
    assert state(page)['quote'] is None
    assert state(page)['change'] == CHANGE
    assert page.evaluate('EvidenceChain.verify(s).ok')


@pytest.mark.parametrize('palette', ['obsidian', 'mineral', 'archive'])
@pytest.mark.parametrize('theme', ['dark', 'light'])
def test_guided_keyboard_mobile_targets_reduced_motion(page, palette, theme):
    page.set_viewport_size({'width': 375, 'height': 812})
    page.emulate_media(reduced_motion='reduce')
    start(page)
    page.evaluate('([p,t])=>{document.documentElement.dataset.palette=p;document.documentElement.dataset.theme=t}', [palette, theme])
    page.locator('#expandWalkthrough').focus(); page.keyboard.press('Enter')
    expect(page.locator('#expandWalkthrough')).to_have_attribute('aria-expanded', 'true')
    page.keyboard.press('Tab'); expect(page.locator('#restartWalkthrough')).to_be_focused()
    page.keyboard.press('Tab'); expect(page.locator('#hideWalkthrough')).to_be_focused()
    page.keyboard.press('Space'); expect(page.locator('#showWalkthrough')).to_be_focused()
    page.keyboard.press('Enter'); expect(page.locator('#expandWalkthrough')).to_be_focused()
    button = page.get_by_role('button', name='Take me there: Analyse', exact=True).filter(visible=True)
    button.focus(); page.keyboard.press('Enter'); expect(page.locator('#analyze')).to_be_focused()
    assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    for button in page.locator('#judgeWalkthrough button:visible').all():
        box = button.bounding_box()
        assert box['height'] >= 44 and box['width'] >= 44
        assert button.evaluate('(n)=>getComputedStyle(n).animationName') == 'none'
    contrast = page.locator('#judgeWalkthrough').evaluate(r'''host=>{
      const rgb=s=>{const c=s.match(/[\d.]+/g).map(Number);return s.startsWith('color(srgb ')?[...c.slice(0,3).map(v=>v*255),c[3]??1]:c;};
      const lum=c=>c.slice(0,3).map(v=>{v/=255;return v<=.04045?v/12.92:((v+.055)/1.055)**2.4;}).reduce((s,v,i)=>s+v*[.2126,.7152,.0722][i],0);
      return [...host.querySelectorAll('p,h2,h3,button,.judge-step-state')].filter(n=>n.getClientRects().length).map(n=>{
        let bg=[0,0,0],parents=[];for(let p=n;p;p=p.parentElement)parents.unshift(p);
        for(const p of parents){const c=rgb(getComputedStyle(p).backgroundColor),a=c[3]??1;bg=bg.map((v,i)=>c[i]*a+v*(1-a));}
        const a=lum(rgb(getComputedStyle(n).color)),b=lum(bg);return (Math.max(a,b)+.05)/(Math.min(a,b)+.05);
      });
    }''')
    assert contrast and min(contrast) >= 4.5
    assert state(page) is None


def test_guided_storage_failure_does_not_break_controls(page):
    page.add_init_script("const native=Storage.prototype.setItem;Storage.prototype.setItem=function(k,v){if(k==='briefready-judge-walkthrough-v1')throw new DOMException('Disabled','QuotaExceededError');return native.call(this,k,v)}")
    page.reload(); start(page)
    expect(page.locator('#judgeGuideHint')).to_contain_text('cannot be saved')
    page.locator('#analyze').click()
    expect(page.locator('#requirements .req').first).to_be_visible()
    assert state(page)['analysisSource'] == REQUEST
    assert page.evaluate('EvidenceChain.verify(s).ok')


def test_empty_states_and_prerequisites_offer_real_next_steps(page):
    start(page); page.locator('#analyze').click()
    expect(page.locator('#requirements .req').first).to_be_visible()
    page.locator('#expandWalkthrough').click(); visit(page, 'ScopeGuard')
    expect(page.locator('#judgeGuideHint')).to_contain_text('Save a baseline first')
    assert len(state(page)['versions']) == 0
    visit(page, 'History')
    expect(page.locator('#versions')).to_contain_text('Review the Brief')
    page.locator('#driftTabPending').click()
    expect(page.locator('#driftPanelPending')).to_contain_text('Load the example change request')
    nav(page, 'analysis'); page.locator('#request').fill('Build a business website with a contact form.')
    page.once('dialog', lambda d:d.accept())
    page.locator('#analyze').click()
    expect(page.locator('#analyze')).to_be_enabled()
    page.wait_for_function("s.analysisSource==='Build a business website with a contact form.'")
    nav(page, 'clarify')
    expect(page.locator('#interpretations')).to_contain_text('Continue with its evidence and questions')
    assert state(page)['versions'] == [] and state(page)['quote'] is None


def test_scopeguard_hint_is_text_only_and_preserves_suggested_classifications(page):
    hint = 'The app suggests cautiously. You decide: for this example, review login, cart and card payments and the three extra pages as Scope expansion, and the colour change as Included revision. Then continue to ScopePrice.'
    explanation = "An extra generic 'Additional request' row can appear for wording the rules do not recognise. Review it or leave it Unclear; Unclear items are never charged."
    start(page); page.locator('#analyze').click()
    expect(page.locator('#requirements .req').first).to_be_visible()
    nav(page, 'brief'); page.locator('#reviewed').check(); page.locator('#baseline').click()
    expect(page.locator('#scope')).to_be_visible()
    page.locator('#loadExampleChange').click()
    with page.expect_response('**/api/compare') as response:
        page.locator('#compare').click()
    suggested = response.value.json()['changes']
    expect(page.locator('#changes .req')).to_have_count(len(suggested))
    before = state(page)
    expected = [(row['key'], row['classification']) for row in suggested]
    assert [(row['key'], row['classification']) for row in before['changes']] == expected
    assert all(not row['selected'] for row in before['changes'])
    assert before['quote'] is None and len(before['versions']) == 1
    assert next(row for row in before['changes'] if row['title'] == 'Additional request')['classification'] == 'Unclear'
    page.locator('#expandWalkthrough').click(); visit(page, 'ScopeGuard')
    expect(page.locator('#judgeGuideSteps [data-step="4"]')).to_contain_text(hint)
    expect(page.locator('[data-explains=changes]')).to_have_text(explanation)
    visit(page, 'ScopePrice'); visit(page, 'ScopeGuard')
    assert state(page) == before
    assert page.locator('#changes select').evaluate_all('(nodes)=>nodes.map(n=>n.value)') == [label for _, label in expected]
    page.reload()
    expect(page.locator('[data-explains=changes]')).to_have_text(explanation)
    assert state(page) == before
    assert page.evaluate('EvidenceChain.verify(s).ok')


def test_real_detailed_example_full_explicit_journey_and_observed_output(page):
    requests = []
    page.on('request', lambda req: requests.append(json.loads(req.post_data)) if '/api/' in req.url else None)
    start(page)
    assert requests == []
    page.locator('#analyze').click()
    expect(page.locator('#requirements .req').first).to_be_visible()
    observed = page.evaluate('''()=>({counts:Object.fromEntries(['Confirmed','Unclear','Missing'].map(k=>[k,s.requirements.filter(r=>r.status===k).length])),scenario_comparison:s.analysis.interpretations.length>0,top_questions:Clarifier.plan(s).questions.slice(0,3).map(q=>q.question),provider:s.analysis.ai.status})''')
    assert observed['provider'] in ('not_requested', 'not_configured')
    assert requests[0]['use_ai'] is False
    assert progress(page)['completed'] == [0]
    visit(page, 'Inspect evidence')
    page.locator('#requirements .evidence summary').first.click()
    expect(page.locator('#judgeGuideProgress')).to_contain_text('2 completed')
    visit(page, 'Questions')
    question = page.locator('#questions [data-key=orders]')
    question.locator('.question-context summary').click()
    expect(question).to_contain_text('assumed')
    expect(question.get_by_role('button', name='Defer question')).to_be_visible()
    question.get_by_label('Scenario answer for orders').select_option('undecided')
    question.get_by_role('button', name='Record scenario answer').click()
    expect(page.locator('#judgeGuideProgress')).to_contain_text('3 completed')
    assert state(page)['versions'] == [] and state(page)['quote'] is None
    visit(page, 'Baseline')
    page.locator('#reviewed').check(); page.locator('#baseline').click()
    expect(page.locator('#scope')).to_be_visible()
    assert len(state(page)['versions']) == 1
    page.locator('#loadExampleChange').click()
    expect(page.locator('#change')).to_have_value(CHANGE)
    page.locator('#compare').click()
    expect(page.locator('#changes .req').first).to_be_visible()
    observed['changes'] = page.evaluate('s.changes.map(r=>({key:r.key,title:r.title,classification:r.classification}))')
    observed['pending_drift'] = page.evaluate('ScopeDrift.evaluate(s).pending.counts')
    observed['approved_drift'] = page.evaluate('ScopeDrift.evaluate(s).approved.counts')
    assert state(page)['versions'][0]['price'] == 30000 and state(page)['quote'] is None
    for row in page.locator('#changes .req').all():
        key = row.get_attribute('data-key')
        decision = 'Included revision' if key == 'design' else 'Scope expansion' if key in ('auth', 'cart', 'payment', 'pages') else 'Clarification'
        row.locator('select').select_option(decision)
    assert 4 in progress(page)['completed']
    visit(page, 'ScopePrice')
    # Presenter explicitly selects each charge; the guide never does this.
    for row in page.locator('#prices .price-row').all():
        checkbox = row.locator('input[type=checkbox]')
        if checkbox.is_enabled(): checkbox.check()
    page.locator('#calculate').click()
    expect(page.locator('#quote .quote')).to_be_visible()
    assert len(state(page)['versions']) == 1
    observed['demonstration_quote'] = state(page)['quote']
    page.once('dialog', lambda d:d.accept()); page.locator('#approveChange').click()
    expect(page.locator('#versions .req')).to_have_count(2)
    assert 5 in progress(page)['completed']
    page.locator('#verifyChain').click()
    expect(page.locator('#verificationResult')).to_contain_text('PASS')
    page.locator('#copyHead').click()
    expect(page.locator('#error')).to_have_text('Copied to clipboard.')
    for tab in ['#driftTabApproved', '#driftTabPending', '#driftTabHistory']: page.locator(tab).click()
    expect(page.locator('#judgeGuideProgress')).to_contain_text('7 completed')
    saved = state(page)
    page.reload()
    assert state(page) == saved
    assert progress(page)['completed'] == list(range(7))
    assert all(r['use_ai'] is False for r in requests if 'use_ai' in r)
    observed['approved_after_demonstration'] = page.evaluate('ScopeDrift.evaluate(s).approved.counts')
    with page.expect_download() as download: page.locator('#export').click()
    exported = json.loads(open(download.value.path(), encoding='utf-8').read())
    assert GUIDE not in json.dumps(exported) and 'completed' not in exported
    assert exported['integrity']['head'] == saved['integrity']['head']
    (RESULTS / 'judge-example-results.json').write_text(json.dumps(observed, indent=2), encoding='utf-8')
