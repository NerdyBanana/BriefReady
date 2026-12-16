"""New policy regression projects; never part of the frozen evaluation splits."""
import json
import os
from pathlib import Path

import pytest
from playwright.sync_api import expect
from test_browser import server, browser, context, page, analyse, nav, state, KEY
from test_round3_browser import scenario

ROOT=Path(__file__).resolve().parents[2]
CASES=[json.loads(p.read_text(encoding='utf-8')) for p in sorted((ROOT/'evaluation/cases_regression').glob('*.json'))]
pytestmark=[pytest.mark.e2e,pytest.mark.skipif(os.getenv('BRIEFREADY_E2E')!='1',reason='Set BRIEFREADY_E2E=1')]


def in_queue(page):
    return page.evaluate('key=>Clarifier.plan(JSON.parse(localStorage.getItem(key))).questions.some(q=>q.key==="availability")',KEY)


@pytest.mark.parametrize('case',CASES,ids=lambda c:c['id'])
def test_enquiry_availability_requires_its_own_review_and_keeps_history(page,case):
    manifest=json.loads((ROOT/'evaluation/manifest.json').read_text())
    assert case['split']=='regression' and case['labels']['by']
    assert all(case['project_id']!=json.loads((ROOT/'evaluation'/p).read_text())['project_id']
               for p in manifest['development']+manifest['held_out'])
    analyse(page,case['message']);nav(page,'brief')
    page.locator('#reviewed').check();page.locator('#baseline').click()
    original=state(page)
    nav(page,'clarify');scenario(page,'booking_type',case['booking_answer'])
    assert in_queue(page)
    # The enquiry prior cannot provide a probability for this retained decision.
    assert page.evaluate('key=>Clarifier.plan(JSON.parse(localStorage.getItem(key))).questions.find(q=>q.key==="availability").information',KEY) is None
    q=page.locator('#questions [data-key=availability]')
    if not q.is_visible():page.locator('#moreQuestions > summary').click()
    q.locator('input').fill(case['availability_answer']);page.locator('#apply').click()
    assert in_queue(page)  # Recording alone is never review.
    row=page.locator('#editor [data-key=availability]')
    if case['review']:
        if case['review']['excluded']:row.get_by_label('Explicitly excluded',exact=True).check()
        row.locator('select').select_option(case['review']['status'])
    assert in_queue(page)==case['expected_in_queue']
    saved=state(page);answer=next(r for r in saved['requirements'] if r['key']=='availability')
    assert answer['answer_evidence'][-1]['text']==case['availability_answer']
    assert answer['answer_evidence'][-1]['id'] and answer['rid']
    for key in ['versions','quote','base','rates','revisionUsed','changes']:
        assert saved[key]==original[key],key
    page.reload();assert state(page)==saved
    assert in_queue(page)==case['expected_in_queue']
    assert page.evaluate('key=>EvidenceChain.verify(JSON.parse(localStorage.getItem(key))).ok',KEY)


def test_confirmation_without_recorded_availability_answer_does_not_prune(page):
    analyse(page,'Build a booking system.');nav(page,'clarify');scenario(page,'booking_type','enquiry')
    nav(page,'brief');page.locator('#editor [data-key=availability] select').select_option('Confirmed')
    assert in_queue(page)
    assert not state(page)['versions'] and state(page)['quote'] is None and state(page)['base']==30000
