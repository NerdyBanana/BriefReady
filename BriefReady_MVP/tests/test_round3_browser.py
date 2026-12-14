"""Round 3 guest workflows and adversarial browser-domain cases."""
import json
import os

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
