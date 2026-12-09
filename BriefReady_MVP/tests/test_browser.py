"""Real browser tests. Enable explicitly with BRIEFREADY_E2E=1."""
import json
import os
import socket
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

import pytest
from playwright.sync_api import sync_playwright, expect

ROOT = Path(__file__).resolve().parents[1]
RESULTS = ROOT / 'test-results'
KEY = 'briefready-mvp-v1'
pytestmark = [pytest.mark.e2e, pytest.mark.skipif(os.getenv('BRIEFREADY_E2E') != '1', reason='Set BRIEFREADY_E2E=1 for browser tests')]


@pytest.fixture(scope='module')
def server():
    with socket.socket() as sock:
        sock.bind(('127.0.0.1', 0))
        port = sock.getsockname()[1]
    url = f'http://127.0.0.1:{port}'
    env = dict(os.environ, GEMINI_API_KEY='')
    RESULTS.mkdir(exist_ok=True)
    with (RESULTS / 'browser-server.log').open('w') as log:
        process = subprocess.Popen([sys.executable, '-m', 'uvicorn', 'app:app', '--host', '127.0.0.1', '--port', str(port)], cwd=ROOT, env=env, stdout=log, stderr=log)
        try:
            for _ in range(100):
                try:
                    with urllib.request.urlopen(url + '/health', timeout=1) as response:
                        if response.status == 200:
                            break
                except OSError:
                    if process.poll() is not None:
                        pytest.fail('Local server exited; see test-results/browser-server.log')
                    time.sleep(.1)
            else:
                pytest.fail('Local server failed to start')
            yield url
        finally:
            process.terminate()
            process.wait(timeout=10)


@pytest.fixture(scope='module')
def browser():
    with sync_playwright() as p:
        browser = p.chromium.launch()
        yield browser
        browser.close()


@pytest.fixture
def context(browser):
    context = browser.new_context(permissions=['clipboard-read', 'clipboard-write'], viewport={'width': 1440, 'height': 1000})
    yield context
    context.close()


@pytest.fixture
def page(context, server, request):
    page = context.new_page()
    errors = []
    page.on('pageerror', lambda error: errors.append(str(error)))
    page.goto(server + '/#analysis')
    yield page
    page.screenshot(path=str(RESULTS / (request.node.name + '.png')), full_page=True)
    assert errors == [], errors


def state(page):
    return page.evaluate('(key) => JSON.parse(localStorage.getItem(key))', KEY)


def nav(page, tab):
    if tab in ('clarify', 'brief') and not page.locator(f'[data-tab={tab}]').is_visible():
        nav(page, 'analysis')
    if not page.locator(f'[data-tab={tab}]').is_visible():
        page.locator('#menuToggle').click()
    page.locator(f'[data-tab={tab}]').click()


def analyse(page, text=None):
    if text is None:
        page.locator('#demo').click()
    else:
        page.locator('#request').fill(text)
    page.locator('#analyze').click()
    expect(page.locator('#requirements .req').first).to_be_visible()
    expect(page.locator('#analyze')).to_be_enabled()


def fill_acceptance(page, label, text):
    field = page.get_by_label(label, exact=True)
    if not field.is_visible():
        field.locator('..').locator('summary').click()
    field.fill(text)


def test_page_growth_preserves_the_reviewed_total_across_versions(page):
    baseline(page)
    page.locator('#change').fill('Add three more pages.')
    page.locator('#compare').click()
    row = page.locator('#changes [data-key=pages]')
    expect(row.locator('.quantity-delta')).to_contain_text('8 proposed')
    assert state(page)['versions'][0]['price'] == 30000
    assert not state(page)['changes'][0]['selected']
    nav(page, 'price')
    price_row = page.locator('#prices [data-key=pages]')
    price_row.get_by_label('Pages amount', exact=True).fill('4500')
    price_row.get_by_label('Pages amount', exact=True).press('Tab')
    price_row.locator('input[type=checkbox]').check()
    page.locator('#calculate').click()
    expect(page.locator('#quote')).to_contain_text('34,500')
    page.on('dialog', lambda dialog: dialog.accept())
    page.locator('#approveChange').click()
    expect(page.locator('#versions .req')).to_have_count(2)
    approved = next(r for r in state(page)['versions'][-1]['requirements'] if r['key'] == 'pages')
    assert approved['detail'] == '8 pages (reviewed total)'
    assert approved['quote'] == 'Add three more pages'
    nav(page, 'scope')
    page.locator('#change').fill('Add two more pages.')
    page.locator('#compare').click()
    expect(page.locator('#changes .quantity-delta')).to_contain_text('10 proposed')
    assert state(page)['versions'][-1]['price'] == 34500


def test_comparison_evidence_is_readable_as_soon_as_results_arrive(page):
    baseline(page)
    page.locator('#compare').click()
    evidence = page.locator('#changes .comparison').first
    expect(evidence).to_be_visible()
    opacity = evidence.evaluate('(node) => Number(getComputedStyle(node).opacity)')
    assert opacity == 1, 'Source evidence must not fade in from unreadable opacity'
    expect(evidence).to_contain_text('APPROVED SCOPE')
    expect(evidence).to_contain_text('NEW CLIENT REQUEST')


def test_custom_match_requires_explicit_link_and_classification_review(page):
    analyse(page, 'Export monthly sales reports as CSV.')
    nav(page, 'brief')
    page.locator('#editor .edit-row').first.get_by_role('combobox').select_option('Confirmed')
    page.locator('#reviewed').check()
    page.locator('#baseline').click()
    original_key = state(page)['versions'][0]['requirements'][0]['key']
    page.locator('#change').fill('Download monthly sales reports as CSV.')
    page.locator('#compare').click()
    candidate = page.locator('#changes .match-candidate')
    expect(candidate).to_contain_text('Possible existing deliverable')
    assert state(page)['changes'][0]['key'] != original_key
    candidate.get_by_role('button', name='Use this baseline match', exact=True).click()
    change = state(page)['changes'][0]
    assert change['key'] == original_key
    assert change['classification'] == 'Unclear' and not change['selected']
    assert change['match_method'] == 'Reviewed wording match'
    assert state(page)['quote'] is None and len(state(page)['versions']) == 1
    page.reload()
    expect(page.locator('#changes .operation')).to_contain_text('Reviewed wording match')
    assert state(page)['changes'][0]['classification'] == 'Unclear'


def test_priority_questions_keep_every_remaining_answer_accessible(page):
    analyse(page)
    nav(page, 'clarify')
    assert page.locator('#questions > .edit-row').count() == 5
    more = page.locator('#moreQuestions')
    assert more.locator('.edit-row').count() > 0
    expect(more.locator('.edit-row').first).not_to_be_visible()
    more.locator('summary').first.click()
    answer = more.locator('.edit-row input').first
    expect(answer).to_be_visible()
    key = more.locator('.edit-row').first.get_attribute('data-key')
    answer.fill('Client will confirm this detail in the review meeting.')
    answer.press('Tab')
    page.locator('#apply').click()
    reviewed = next(r for r in state(page)['requirements'] if r['key'] == key)
    assert reviewed['status'] == 'Unclear'
    assert reviewed['answer_evidence'][-1]['text'] == 'Client will confirm this detail in the review meeting.'


def baseline(page):
    analyse(page)
    nav(page, 'brief')
    page.locator('#reviewed').check()
    page.locator('#baseline').click()
    expect(page.locator('#scope')).to_be_visible()
    assert len(state(page)['versions']) == 1


def compare_sample(page):
    page.locator('#compare').click()
    expect(page.locator('#changes .req')).to_have_count(4)
    for row in page.locator('#changes .req').all():
        key = row.get_attribute('data-key')
        row.locator('select').select_option('Included revision' if key == 'design' else 'Scope expansion')


def price_sample(page):
    nav(page, 'price')
    for row in page.locator('#prices .price-row').all():
        checkbox = row.locator('input[type=checkbox]')
        if checkbox.is_enabled():
            checkbox.check()
    page.locator('#calculate').click()
    expect(page.locator('#quote .quote')).to_be_visible()


def approve(page):
    page.once('dialog', lambda dialog: dialog.accept())
    page.locator('#approveChange').click()
    expect(page.locator('#history')).to_be_visible()


def test_complete_sample_copy_approval_and_reload(page):
    baseline(page)
    original = state(page)['versions'][0]
    compare_sample(page)
    price_sample(page)
    expect(page.locator('#quote')).to_contain_text('46,000')
    page.locator('#copyQuote').click()
    copied = page.evaluate('navigator.clipboard.readText()')
    assert '46,000' in copied and 'Design —' not in copied
    approve(page)
    saved = state(page)
    assert saved['versions'][0] == original
    assert len(saved['versions']) == 2
    assert {'auth', 'cart', 'payment'} <= {n['id'] for n in saved['analysis']['graph']['nodes']}
    assert saved['versions'][1]['price'] == 46000
    assert saved['revisionUsed'] == 1
    page.reload()
    nav(page, 'history')
    expect(page.locator('#versions .req')).to_have_count(2)
    nav(page, 'brief')
    page.locator('#copyBrief').click()
    brief = page.evaluate('navigator.clipboard.readText()')
    assert 'Customer authentication' in brief and '46,000' in brief
    assert original['request'] in brief
    assert '<script' not in brief


def test_graph_drag_zoom_filter_and_keyboard(page):
    analyse(page, 'Build a modern website with a product catalogue and booking system.')
    nav(page, 'clarify')
    assert page.locator('#graph svg .graph-node').count() > 5
    assert page.locator('#graph svg .graph-edge').count() > 0
    boxes = [node.bounding_box() for node in page.locator('#graph .graph-node').all()]
    for i, a in enumerate(boxes):
        for b in boxes[i+1:]:
            assert not (a['x'] < b['x'] + b['width'] and b['x'] < a['x'] + a['width'] and
                        a['y'] < b['y'] + b['height'] and b['y'] < a['y'] + a['height']), 'Graph nodes overlap'
    page.locator('#graph [data-node=website]').focus()
    page.keyboard.press('Enter')
    expect(page.locator('#graphDetail')).to_contain_text('Website')
    before = page.locator('#graph svg > g').get_attribute('transform')
    page.get_by_role('button', name='Zoom in', exact=True).click()
    assert before != page.locator('#graph svg > g').get_attribute('transform')
    page.get_by_role('button', name='Reset view', exact=True).click()
    node = page.locator('#graph [data-node=website]')
    node.hover()
    previous = node.get_attribute('transform')
    box = node.bounding_box()
    page.mouse.move(box['x'] + box['width'] / 2, box['y'] + box['height'] / 2)
    page.mouse.down()
    page.mouse.move(box['x'] + box['width'] / 2 + 30, box['y'] + box['height'] / 2 + 20)
    page.mouse.up()
    assert node.get_attribute('transform') != previous
    canvas = page.locator('#graph .graph-viewport')
    canvas.evaluate('(node) => {node.scrollTop = 0; node.scrollLeft = 0;}')
    canvas.hover()
    svg = canvas.bounding_box()
    x, y = svg['x'] + svg['width'] / 2, svg['y'] + svg['height'] / 2
    previous_pan = page.locator('#graph svg > g').get_attribute('transform')
    page.mouse.move(x, y)
    page.mouse.down()
    page.mouse.move(x + 35, y + 25)
    page.mouse.up()
    assert page.locator('#graph svg > g').get_attribute('transform') != previous_pan
    page.get_by_label('Filter graph status').select_option('Missing')
    assert not node.is_visible()
    assert page.locator('#graph .graph-node.Missing:visible').count() > 0
    page.get_by_label('Filter graph status').select_option('All')
    page.locator('#interpretations button').nth(1).click()
    expect(page.locator('#simulationResult')).to_contain_text('payment provider')
    assert not state(page)['versions']
    assert not any(r['key'] == 'payment' for r in state(page)['requirements'])
    page.get_by_role('button', name='Other / undecided', exact=True).click()
    expect(page.locator('#simulationResult')).to_have_count(0)
    assert state(page)['interpretation'] is None


def test_answers_editable_brief_and_source_preservation(page):
    analyse(page, 'Build a modern website with a contact form.')
    original = state(page)['analysisSource']
    nav(page, 'clarify')
    page.get_by_label('Answer: What is the agreed budget?', exact=True).fill('INR 30000 agreed by client')
    page.locator('#apply').click()
    row = page.locator('#editor [data-key=budget]')
    expect(row.locator('input[type=text]')).to_have_value('INR 30000 agreed by client')
    expect(row.locator('select')).to_have_value('Unclear')
    row.locator('select').select_option('Confirmed')
    page.locator('#reviewed').check()
    page.locator('#editor [data-key=contact] input[type=text]').fill('Contact form sends email to the owner')
    page.locator('#editor [data-key=contact] input[type=text]').press('Tab')
    expect(page.locator('#reviewed')).not_to_be_checked()
    page.locator('#copyBrief').click()
    copied = page.evaluate('navigator.clipboard.readText()')
    assert 'Contact form sends email to the owner' in copied
    assert 'What is the agreed budget?' not in copied
    page.locator('#reviewed').check()
    page.locator('#baseline').click()
    saved = state(page)['versions'][0]
    assert saved['request'] == original
    contact = next(r for r in saved['requirements'] if r['key'] == 'contact')
    assert 'contact form' in contact['quote']
    assert contact['detail'] != contact['quote']


def test_stale_quote_and_unselected_charge_are_blocked(page):
    baseline(page)
    compare_sample(page)
    nav(page, 'price')
    page.locator('#calculate').click()
    expect(page.locator('#quote .quote')).to_be_visible()
    page.locator('#approveChange').click()
    expect(page.locator('#error')).to_contain_text('Select every approved billable item')
    assert len(state(page)['versions']) == 1
    for checkbox in page.locator('#prices input[type=checkbox]:enabled').all():
        checkbox.check()
    page.locator('#calculate').click()
    expect(page.locator('#quote .quote')).to_be_visible()
    page.locator('#discount').fill('10')
    expect(page.locator('#quote .quote')).to_have_count(0)
    page.locator('#approveChange').click()
    expect(page.locator('#error')).to_contain_text('Calculate the current quotation')
    nav(page, 'scope')
    page.locator('#change').fill('Add an admin dashboard instead.')
    nav(page, 'price')
    page.locator('#calculate').click()
    expect(page.locator('#error')).to_contain_text('Analyse changes again')
    assert len(state(page)['versions']) == 1


def test_defects_and_included_revision_allowance(page):
    baseline(page)
    page.locator('#change').fill('Fix broken contact form.')
    page.locator('#compare').click()
    expect(page.locator('#changes .req')).to_have_count(1)
    expect(page.locator('#changes select')).to_have_value('Defect correction')
    nav(page, 'price')
    expect(page.locator('#prices input[type=checkbox]')).to_be_disabled()
    page.locator('#calculate').click()
    expect(page.locator('#quote')).to_contain_text('30,000')
    assert state(page)['quote']['additional'] == '0'
    approve(page)
    assert state(page)['revisionUsed'] == 0
    nav(page, 'scope')
    page.locator('#change').fill('Change the homepage colour to black.')
    page.locator('#compare').click()
    expect(page.locator('#changes .req')).to_have_count(1)
    page.locator('#changes select').select_option('Extra revision')
    nav(page, 'price')
    page.locator('#prices input[type=checkbox]').check()
    page.locator('#calculate').click()
    expect(page.locator('#error')).to_contain_text('Included revision allowance remains')


def test_separate_browser_contexts_are_isolated(page, browser, server):
    analyse(page)
    with browser.new_context() as other:
        isolated = other.new_page()
        isolated.goto(server + '/#analysis')
        expect(isolated.locator('#request')).to_have_value('')
        assert isolated.evaluate('(key) => localStorage.getItem(key)', KEY) is None


def test_same_origin_tabs_prevent_overwrite(page, context, server):
    analyse(page)
    other = context.new_page()
    other.goto(server + '/#analysis')
    other.locator('#project').fill('Newer project name from second tab')
    expect(page.locator('#error')).to_contain_text('changed in another tab')
    page.locator('#project').fill('Stale tab attempted overwrite')
    assert state(other)['project'] == 'Newer project name from second tab'
    page.reload()
    expect(page.locator('#project')).to_have_value('Newer project name from second tab')


def test_xss_and_small_screen_layout(page):
    page.set_viewport_size({'width': 375, 'height': 812})
    analyse(page, 'Build a website. <img src=x onerror="window.compromised=true">')
    assert page.evaluate('window.compromised') is None
    assert page.locator('#requirements img').count() == 0
    for tab in ('analysis', 'clarify', 'brief', 'scope', 'price', 'history'):
        nav(page, tab)
        assert page.evaluate('document.documentElement.scrollWidth <= window.innerWidth'), tab
    page.screenshot(path=str(RESULTS / 'mobile-375.png'), full_page=True)


def test_api_failure_and_clipboard_fallback(page):
    page.route('**/api/analyze', lambda route: route.fulfill(status=503, content_type='application/json', body='{"detail":"Temporarily unavailable"}'))
    page.locator('#request').fill('Build a website')
    page.locator('#analyze').click()
    expect(page.locator('#error')).to_contain_text('503')
    expect(page.locator('#analyze')).to_be_enabled()
    page.unroute('**/api/analyze')
    analyse(page, 'Build a website')
    nav(page, 'brief')
    page.evaluate("Object.defineProperty(navigator, 'clipboard', {value: {writeText: () => Promise.reject(new Error('denied'))}, configurable: true})")
    page.locator('#copyBrief').click()
    expect(page.locator('#copyFallback')).to_be_visible()
    assert 'Website' in page.locator('#copyFallback').input_value()


def test_corrupt_storage_recovers_without_js_error(page):
    page.evaluate('(key) => localStorage.setItem(key, "not-json")', KEY)
    page.reload()
    expect(page.locator('#error')).to_contain_text('could not be read')
    page.once('dialog', lambda dialog: dialog.accept())
    page.locator('#reset').click()
    expect(page.locator('#request')).to_have_value('')
    analyse(page, 'Build a website')
    assert state(page)['analysis'] is not None


def test_storage_denied_still_allows_temporary_work(context, server):
    context.add_init_script("Object.defineProperty(window, 'localStorage', {get: () => {throw new DOMException('Denied', 'SecurityError')}})")
    page = context.new_page()
    page.goto(server + '/#analysis')
    expect(page.locator('#error')).to_contain_text('temporary')
    analyse(page, 'Build a website')
    expect(page.locator('#requirements .req').first).to_be_visible()
    nav(page, 'history')
    with page.expect_download() as download:
        page.locator('#export').click()
    assert download.value.suggested_filename == 'briefready-workspace.json'


def test_export_original_and_versions(page):
    baseline(page)
    nav(page, 'history')
    with page.expect_download() as info:
        page.locator('#export').click()
    file = RESULTS / 'synthetic-export.json'
    info.value.save_as(file)
    exported = json.loads(file.read_text())
    assert exported['versions'][0]['request'] == exported['analysisSource']
    assert len(exported['versions']) == 1


def test_hourly_quote_and_acceptance_criteria(page):
    analyse(page)
    nav(page, 'brief')
    fill_acceptance(page, 'Contact form acceptance criteria', 'Submitting a valid enquiry sends an email to the agreed inbox.')
    page.locator('#copyChecklist').click()
    assert 'valid enquiry sends an email' in page.evaluate('navigator.clipboard.readText()')
    page.locator('#reviewed').check()
    page.locator('#baseline').click()
    compare_sample(page)
    nav(page, 'price')
    page.get_by_label('Customer authentication pricing mode', exact=True).select_option('hourly')
    page.get_by_label('Customer authentication estimated hours', exact=True).fill('2.5')
    for checkbox in page.locator('#prices input[type=checkbox]:enabled').all():
        checkbox.check()
    page.locator('#calculate').click()
    expect(page.locator('#quote')).to_contain_text('44,750')
    page.locator('#copyQuote').click()
    assert '2.5 hours' in page.evaluate('navigator.clipboard.readText()')
    approve(page)
    assert state(page)['versions'][-1]['price'] == 44750
    assert next(r for r in state(page)['versions'][0]['requirements'] if r['key'] == 'contact')['acceptance']
    nav(page, 'price')
    page.locator('#approveChange').click()
    assert len(state(page)['versions']) == 2


def test_removal_approval_and_rejected_request_history(page):
    baseline(page)
    page.locator('#change').fill('Remove the contact form.')
    page.locator('#compare').click()
    expect(page.locator('#changes .req')).to_have_count(1)
    expect(page.locator('#changes')).to_contain_text('remove')
    page.locator('#changes select').select_option('Included revision')
    nav(page, 'price')
    page.locator('#calculate').click()
    expect(page.locator('#quote')).to_contain_text('30,000')
    approve(page)
    contact = next(r for r in state(page)['versions'][-1]['requirements'] if r['key'] == 'contact')
    assert contact['excluded']
    before = state(page)['versions']
    nav(page, 'scope')
    page.locator('#change').fill('Add an admin dashboard.')
    page.locator('#compare').click()
    expect(page.locator('#changes .req')).to_have_count(1)
    page.locator('#scope details').last.locator('summary').click()
    page.locator('#rejectionReason').fill('Client chose to defer the dashboard.')
    page.once('dialog', lambda dialog: dialog.accept())
    page.locator('#rejectChange').click()
    expect(page.locator('#history')).to_be_visible()
    assert state(page)['versions'] == before
    assert state(page)['decisions'][0]['reason'] == 'Client chose to defer the dashboard.'
    page.reload()
    nav(page, 'history')
    expect(page.locator('#versions')).to_contain_text('Rejected request')


def test_one_extra_revision_fee_for_multiple_items(page):
    analyse(page)
    nav(page, 'brief')
    page.locator('#allowance').fill('0')
    page.locator('#reviewed').check()
    page.locator('#baseline').click()
    page.locator('#change').fill('Change homepage colour to blue. Change contact form layout.')
    page.locator('#compare').click()
    expect(page.locator('#changes .req')).to_have_count(2)
    for select in page.locator('#changes select').all():
        select.select_option('Extra revision')
    nav(page, 'price')
    for checkbox in page.locator('#prices input[type=checkbox]:enabled').all():
        checkbox.check()
    page.locator('#calculate').click()
    expect(page.locator('#quote')).to_contain_text('31,000')
    expect(page.locator('#quote')).to_contain_text('One revision event (2 items)')
    approve(page)
    assert state(page)['revisionUsed'] == 1


def test_missing_decision_displays_recorded_answer_evidence(page):
    analyse(page, 'Build a website with a contact form.')
    nav(page, 'clarify')
    page.get_by_label('Answer: What is the agreed budget?', exact=True).fill('INR 30000 agreed in the demo meeting')
    page.locator('#apply').click()
    row = page.locator('#editor [data-key=budget]')
    row.locator('.evidence > summary').click()
    expect(row.locator('.evidence')).to_contain_text('Recorded answer')
    expect(row.locator('.evidence')).to_contain_text('INR 30000 agreed in the demo meeting')
    assert next(r for r in state(page)['requirements'] if r['key'] == 'budget')['quote'] == ''
    page.reload()
    nav(page, 'brief')
    row = page.locator('#editor [data-key=budget]')
    row.locator('.evidence > summary').click()
    expect(row.locator('.evidence')).to_contain_text('INR 30000 agreed in the demo meeting')


def test_conflicting_confirmed_polarities_cannot_be_baselined(page):
    analyse(page, 'Build a website. No login. Add customer login.')
    nav(page, 'brief')
    for control in page.locator('#editor [data-key=auth] select').all():
        control.select_option('Confirmed')
    page.locator('#reviewed').check()
    page.locator('#baseline').click()
    expect(page.locator('#error')).to_contain_text('conflicting')
    assert not state(page)['versions']


def test_clarification_preserves_acceptance_criteria(page):
    analyse(page, 'Build a website. Contact form.')
    nav(page, 'brief')
    fill_acceptance(page, 'Contact form acceptance criteria', 'A valid enquiry reaches the agreed inbox.')
    page.locator('#reviewed').check()
    page.locator('#baseline').click()
    page.locator('#change').fill('Contact form.')
    page.locator('#compare').click()
    expect(page.locator('#changes .req')).to_have_count(1)
    expect(page.locator('#changes select')).to_have_value('Clarification')
    nav(page, 'price')
    page.locator('#calculate').click()
    expect(page.locator('#quote .quote')).to_be_visible()
    approve(page)
    criterion = next(r for r in state(page)['versions'][-1]['requirements'] if r['key'] == 'contact')['acceptance']
    assert criterion == 'A valid enquiry reaches the agreed inbox.'


@pytest.mark.parametrize('corruption', ['graph', 'evidence', 'quote'])
def test_structurally_corrupt_storage_shows_recovery(page, corruption):
    analyse(page)
    page.evaluate('''([key, corruption]) => {
        const data = JSON.parse(localStorage.getItem(key));
        if (corruption === 'graph') data.analysis.graph.nodes = [null];
        if (corruption === 'evidence') data.requirements[0].evidence = [null];
        if (corruption === 'quote') {data.quote = {charges: [null]}; data.quoteSource = 'invalid';}
        localStorage.setItem(key, JSON.stringify(data));
    }''', [KEY, corruption])
    page.reload()
    expect(page.locator('#error')).to_contain_text('could not be read')
    assert state(page) is not None  # Preserve the damaged data until the user chooses recovery.


def test_overview_routes_and_native_history(page, context, server):
    page.goto(server)
    expect(page.locator('#overview')).to_be_visible()
    expect(page.locator('#workspaceChrome')).to_be_hidden()
    page.get_by_role('link', name='Start a project brief').click()
    expect(page).to_have_url(server + '/#analysis')
    nav(page, 'clarify')
    page.go_back()
    expect(page.locator('#analysis')).to_be_visible()
    page.go_forward()
    expect(page.locator('#clarify')).to_be_visible()
    with context.expect_page() as popup:
        page.locator('[data-tab=price]').click(modifiers=['Control'])
    expect(popup.value).to_have_url(server + '/#price')
    expect(page.locator('#clarify')).to_be_visible()
    popup.value.close()


def test_theme_persistence_and_motion_pause(page):
    expect(page.locator('html')).to_have_attribute('data-theme', 'dark')
    page.locator('#themeToggle').click()
    expect(page.locator('html')).to_have_attribute('data-theme', 'light')
    page.locator('#displaySettings > summary').click()
    page.locator('#reduceMotion').check()
    expect(page.locator('html')).to_have_attribute('data-motion', 'off')
    page.reload()
    expect(page.locator('html')).to_have_attribute('data-theme', 'light')
    expect(page.locator('html')).to_have_attribute('data-motion', 'off')
    assert page.locator('.sculpture').evaluate('(node) => getComputedStyle(node).animationName') == 'none'
    nav(page, 'overview')
    expect(page.locator('#overview')).to_be_visible()
    page.locator('#themeToggle').click()
    expect(page.locator('html')).to_have_attribute('data-theme', 'dark')


def test_reduced_motion_and_keyboard_dialog(context, server):
    page = context.new_page()
    page.emulate_media(reduced_motion='reduce')
    page.goto(server)
    expect(page.locator('html')).to_have_attribute('data-motion', 'off')
    assert page.locator('.sculpture').evaluate('(node) => getComputedStyle(node).animationName') == 'none'
    page.locator('#helpOpen').focus()
    page.keyboard.press('Enter')
    expect(page.locator('#helpDialog')).to_be_visible()
    page.keyboard.press('Escape')
    expect(page.locator('#helpDialog')).to_be_hidden()
    expect(page.locator('#helpOpen')).to_be_focused()
    nav(page, 'analysis')
    page.locator('.skip-link').focus()
    page.keyboard.press('Enter')
    expect(page.locator('#mainContent')).to_be_focused()
    expect(page.locator('#analysis')).to_be_visible()
    expect(page).to_have_url(server + '/#analysis')


def test_reviewed_answers_activate_and_prune_dependencies(page):
    analyse(page, 'Build a website with a product catalogue.')
    original = state(page)['analysisSource']
    assert not any(r['key'] == 'payment' for r in state(page)['requirements'])
    nav(page, 'clarify')
    page.get_by_label('Answer: Will customers buy online or only browse the catalogue?', exact=True).fill('Yes, customers will purchase online.')
    page.locator('#apply').click()
    row = page.locator('#editor [data-key=orders]')
    expect(row.locator('select')).to_have_value('Unclear')
    row.locator('select').select_option('Confirmed')
    data = state(page)
    assert any(r['key'] == 'payment' and r['status'] == 'Missing' for r in data['requirements'])
    assert any(r['key'] == 'cart' and r['status'] == 'Missing' for r in data['requirements'])
    assert data['analysisSource'] == original
    assert next(r for r in data['requirements'] if r['key'] == 'orders')['quote'] == ''
    row = page.locator('#editor [data-key=orders]')
    row.locator('input[type=checkbox]').check()
    data = state(page)
    assert not any(r['key'] in ('payment', 'cart', 'fulfilment') for r in data['requirements'])
    assert not data['versions']
    nav(page, 'clarify')
    expect(page.locator('#dependencyList')).not_to_contain_text('Online payments')
    page.reload()
    assert not any(r['key'] == 'payment' for r in state(page)['requirements'])


def test_mobile_navigation_themes_and_filters(page, server):
    page.set_viewport_size({'width': 375, 'height': 812})
    page.goto(server)
    nav(page, 'analysis')
    analyse(page)
    page.locator('#requirementFilter').select_option('Missing')
    assert page.locator('#requirements .req').count() > 0
    assert page.locator('#requirements .req .status').all_text_contents() == ['Missing'] * page.locator('#requirements .req').count()
    page.locator('#themeToggle').click()
    expect(page.locator('html')).to_have_attribute('data-theme', 'light')
    for tab in ('overview', 'analysis', 'clarify', 'brief', 'scope', 'price', 'history'):
        nav(page, tab)
        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth'), tab
    for selector in ('#menuToggle', '#themeToggle', '#helpOpen'):
        box = page.locator(selector).bounding_box()
        assert box['width'] >= 44 and box['height'] >= 44


def test_theme_text_contrast_tokens(page):
    for theme in ('dark', 'light'):
        page.evaluate('(value) => document.documentElement.dataset.theme = value', theme)
        ratio = page.evaluate('''() => {
            const styles = getComputedStyle(document.documentElement);
            const rgb = value => {const c = document.createElement('span'); c.style.color = value; document.body.append(c);
                const result = getComputedStyle(c).color.match(/[\\d.]+/g).slice(0,3).map(Number); c.remove(); return result;};
            const luminance = channels => channels.map(v => {v /= 255; return v <= .04045 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4;}).reduce((n,v,i) => n + v * [.2126,.7152,.0722][i],0);
            const bg = luminance(rgb(styles.getPropertyValue('--bg')));
            return ['--text','--muted'].map(key => {const fg = luminance(rgb(styles.getPropertyValue(key))); return (Math.max(bg,fg)+.05)/(Math.min(bg,fg)+.05);});
        }''')
        assert min(ratio) >= 4.5, (theme, ratio)


def test_editorial_palettes_and_local_fonts(page):
    page.locator('#displaySettings > summary').click()
    for palette in ('mineral', 'archive', 'obsidian'):
        page.locator(f'button[data-palette={palette}]').click()
        expect(page.locator('html')).to_have_attribute('data-palette', palette)
        expect(page.locator(f'button[data-palette={palette}]')).to_have_attribute('aria-pressed', 'true')
    page.locator('button[data-palette=mineral]').click()
    page.reload()
    expect(page.locator('html')).to_have_attribute('data-palette', 'mineral')
    page.evaluate('document.fonts.ready')
    assert page.evaluate('document.fonts.check("16px \'Instrument Sans\'")')
    nav(page, 'overview')
    page.evaluate('document.fonts.ready')
    assert page.evaluate('document.fonts.check("64px Newsreader")')
    assert page.evaluate('Array.from(document.fonts).some(font => font.family.includes("Newsreader") && font.status === "loaded")')
    assert page.locator('#motionToggle').count() == 0
    assert page.locator('#nav > a').count() == 3


def test_graph_focus_clear_keyboard_and_inspector(page):
    analyse(page, 'Build a website with a contact form.')
    nav(page, 'clarify')
    node = page.locator('#graph [data-node=website]')
    node.focus()
    page.keyboard.press('Enter')
    expect(node).to_have_attribute('aria-pressed', 'true')
    expect(page.locator('#graphDetail')).to_contain_text('Website')
    assert page.locator('#graph path.graph-edge.highlight').count() > 0
    before = page.locator('#graph svg > g').get_attribute('transform')
    page.keyboard.press('ArrowRight')
    assert page.locator('#graph svg > g').get_attribute('transform') != before
    page.keyboard.press('Escape')
    expect(page.locator('#graphDetail')).to_be_hidden()
    expect(node).to_have_attribute('aria-pressed', 'false')
    node.focus()
    page.keyboard.press('Enter')
    page.get_by_role('button', name='Review in brief', exact=True).click()
    expect(page.locator('#brief')).to_be_visible()
    assert not state(page)['versions']
