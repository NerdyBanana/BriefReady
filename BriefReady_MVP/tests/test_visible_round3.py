"""Visible scope views, keyboard/contrast/touch and honest startup notice."""
import json
import os

import pytest
from playwright.sync_api import expect
from test_browser import server,browser,context,page,nav,state,baseline,analyse,approve,KEY
from app import build_analysis

pytestmark=[pytest.mark.e2e,pytest.mark.skipif(os.getenv('BRIEFREADY_E2E')!='1',reason='Set BRIEFREADY_E2E=1')]


def compare_free(page,text):
    nav(page,'scope');page.locator('#change').fill(text);page.locator('#compare').click()
    expect(page.locator('#changes .req')).to_have_count(1)
    page.locator('#changes select').select_option('Included revision')


def test_drift_tabs_keyboard_events_reversal_and_reload_reconcile(page):
    baseline(page)
    agreed_price=state(page)['versions'][0]['price']
    for text in ['Add customer login.','Remove customer login.']:
        compare_free(page,text)
        nav(page,'price');page.locator('#calculate').click();expect(page.locator('#quote .quote')).to_be_visible();approve(page)
    saved=state(page)
    assert len(saved['versions'])==3 and all(v['price']==agreed_price for v in saved['versions'])
    expect(page.locator('#driftNetCount')).to_have_text('0')
    expect(page.locator('#driftEventCount')).to_have_text('2')
    expect(page.locator('#driftTransitionCount')).to_have_text('2')
    first=page.locator('#driftTabApproved');first.focus();page.keyboard.press('ArrowRight')
    expect(page.locator('#driftTabPending')).to_be_focused();expect(page.locator('#driftPanelPending')).to_be_visible()
    page.keyboard.press('End');expect(page.locator('#driftTabHistory')).to_be_focused()
    expect(page.locator('#driftPanelHistory')).to_contain_text('2 requirement change events')
    expect(page.locator('#driftPanelHistory .history-transition')).to_have_count(2)
    page.locator('#driftPanelHistory summary').first.click()
    expect(page.locator('#driftPanelHistory .effect-basis').first).to_contain_text('Basis:')
    page.keyboard.press('Tab')
    page.locator('#driftTabHistory').focus();page.keyboard.press('Home');expect(first).to_be_focused()
    page.keyboard.press('ArrowLeft');expect(page.locator('#driftTabHistory')).to_be_focused()
    assert state(page)==saved
    page.reload();nav(page,'history')
    expect(page.locator('#driftNetCount')).to_have_text('0');expect(page.locator('#driftEventCount')).to_have_text('2')
    assert state(page)==saved


def test_pending_unresolved_hypothetical_and_rejection_stay_outside_approved_totals(page):
    baseline(page);approved=state(page)['versions']
    nav(page,'scope');page.locator('#change').fill('Add customer login.');page.locator('#compare').click()
    expect(page.locator('#changes .req')).to_have_count(1)
    nav(page,'history');page.locator('#driftTabPending').click()
    expect(page.locator('#driftPanelPending .drift-unresolved')).to_contain_text('Unclear')
    nav(page,'scope');page.locator('#changes select').select_option('Clarification')
    nav(page,'history');page.locator('#driftTabPending').click()
    pending=page.locator('#driftPanelPending')
    expect(pending.locator('[data-count=added] strong')).to_have_text('1')
    expect(pending.locator('.state-pending').first).to_contain_text('outside approved')
    pending.locator('.impact-paths > summary').click();pending.locator('.impact-path').first.click()
    expect(pending.locator('.state-hypothetical')).to_contain_text('Hypothetical')
    expect(pending.locator('.impact-evidence').first).to_contain_text('Source basis:')
    assert pending.locator('.state-pending').first.evaluate('(n)=>getComputedStyle(n).borderTopStyle')=='dashed'
    assert pending.locator('.state-hypothetical').first.evaluate('(n)=>getComputedStyle(n).borderTopStyle')=='double'
    assert state(page)['versions']==approved and state(page)['quote'] is None
    nav(page,'scope');page.locator('#scope details').last.locator('summary').click()
    page.locator('#rejectionReason').fill('Deferred in synthetic review.')
    page.once('dialog',lambda d:d.accept());page.locator('#rejectChange').click()
    expect(page.locator('#driftNetCount')).to_have_text('0');expect(page.locator('#driftEventCount')).to_have_text('0')
    page.locator('#driftTabHistory').click();expect(page.locator('#driftPanelHistory')).to_contain_text('1 rejected proposals')
    assert state(page)['versions']==approved


@pytest.mark.parametrize('kind',['health','workspace','failure'])
def test_initial_slow_request_notice_after_five_seconds_and_cleared(page,kind):
    page.emulate_media(reduced_motion='reduce')
    page.clock.install(time=1797240000000);page.clock.pause_at(1797240001000);held=[]
    path='**/health' if kind=='health' else '**/api/analyze'
    page.route(path,lambda route:held.append(route))
    if kind=='health':page.reload()
    else:
        page.locator('#request').fill('Build a website.');page.locator('#analyze').click()
    page.wait_for_timeout(100);assert held
    page.locator('#request').focus()
    page.clock.fast_forward(4900);expect(page.locator('#serviceNotice')).to_be_hidden()
    page.clock.fast_forward(200);expect(page.locator('#serviceNotice')).to_contain_text('may be waking up')
    expect(page.locator('#request')).to_be_focused()
    body={'status':'ok','ai_configured':False} if kind=='health' else {'detail':'Unavailable'} if kind=='failure' else build_analysis('Build a website.')
    held[0].fulfill(status=503 if kind=='failure' else 200,content_type='application/json',body=json.dumps(body))
    expect(page.locator('#serviceNotice')).to_be_hidden()
    if kind=='failure':expect(page.locator('#error')).to_contain_text('503')
    page.clock.fast_forward(10000);expect(page.locator('#serviceNotice')).to_be_hidden()


@pytest.mark.parametrize('palette',['obsidian','mineral','archive'])
@pytest.mark.parametrize('theme',['dark','light'])
def test_round3_keyboard_focus_touch_contrast_and_reduced_motion(page,palette,theme):
    page.set_viewport_size({'width':375,'height':812});page.emulate_media(reduced_motion='reduce')
    analyse(page,'Build a website with a product catalogue and a booking system.')
    page.evaluate('''([p,t])=>{document.documentElement.dataset.palette=p;document.documentElement.dataset.theme=t;}''',[palette,theme])
    nav(page,'clarify');node=page.locator('#graph [data-node]').first
    node.focus();page.keyboard.press('Space');expect(node).to_have_attribute('aria-pressed','true')
    box=node.bounding_box();assert box['width']>=44 and box['height']>=44
    assert all(n.evaluate('(n)=>getComputedStyle(n).opacity')=='1' for n in page.locator('#graph .graph-node.dimmed').all())
    page.keyboard.press('Escape');expect(node).to_have_attribute('aria-pressed','false')
    for view in ['clarify','brief','scope','price','history']:
        nav(page,view)
        audit=r'''host=>{
          const visible=n=>!!(n.getClientRects().length)&&getComputedStyle(n).visibility!=='hidden';
          const controls=[...host.querySelectorAll('button,input,select,textarea,summary,[role=tab]')].filter(visible);
          const small=controls.filter(n=>{const r=n.getBoundingClientRect();return r.width<43.9||r.height<43.9;}).map(n=>n.id||n.getAttribute('aria-label')||n.tagName);
          const rgb=s=>{const c=s.match(/[\d.]+/g).map(Number);return s.startsWith('color(srgb ')?[...c.slice(0,3).map(v=>v*255),c[3]??1]:c;};
          const bg=n=>{let out=[0,0,0];const parents=[];for(let p=n;p;p=p.parentElement)parents.unshift(p);
            for(const p of parents){const c=rgb(getComputedStyle(p).backgroundColor),a=c[3]??1;out=out.map((v,i)=>c[i]*a+v*(1-a));}return out;};
          const lum=c=>c.map(v=>{v/=255;return v<=.04045?v/12.92:((v+.055)/1.055)**2.4;}).reduce((s,v,i)=>s+v*[.2126,.7152,.0722][i],0);
          const failures=[];for(const n of host.querySelectorAll('.hint,.scope-state,button,summary,input:not([type=checkbox]),[role=tab]'))if(visible(n)&&!n.disabled){
            const fg=lum(rgb(getComputedStyle(n).color).slice(0,3)),back=lum(bg(n)),ratio=(Math.max(fg,back)+.05)/(Math.min(fg,back)+.05);if(ratio<4.5)failures.push([n.id||n.tagName,ratio]);}
          const contrast=(a,b)=>{a=lum(rgb(a).slice(0,3));b=lum(rgb(b).slice(0,3));return(Math.max(a,b)+.05)/(Math.min(a,b)+.05);};
          const svg=host.querySelector('#graph svg');if(svg){
            for(const text of svg.querySelectorAll('.graph-node text')){const rect=text.closest('.graph-node').querySelector('rect');const ratio=contrast(getComputedStyle(text).fill,getComputedStyle(rect).fill);if(ratio<4.5)failures.push(['graph text',ratio]);}
            for(const edge of svg.querySelectorAll('.graph-edge')){const ratio=contrast(getComputedStyle(edge).stroke,getComputedStyle(svg).backgroundColor);if(ratio<3)failures.push(['graph edge',ratio]);}
          }
          return {small,failures,overflow:document.documentElement.scrollWidth>innerWidth};
        }'''
        report=page.locator('#'+view).evaluate(audit)
        assert report==dict(small=[],failures=[],overflow=False),(palette,theme,view,report)
        control=page.locator('#'+view).locator('button:visible,input:visible,select:visible,summary:visible').first
        control.focus();page.keyboard.press('Tab');page.keyboard.press('Shift+Tab')
        assert control.evaluate('(n)=>parseFloat(getComputedStyle(n).outlineWidth)>=2 && getComputedStyle(n).outlineStyle!=="none"')
    nav(page,'brief');page.locator('#reviewed').check();page.locator('#baseline').click()
    page.locator('#change').fill('Add customer login.');page.locator('#compare').click()
    expect(page.locator('#changes .req')).to_have_count(1);page.locator('#changes select').select_option('Clarification')
    nav(page,'history');saved=state(page)
    for tab,panel in [('Approved','Approved'),('Pending','Pending'),('History','History')]:
        page.locator('#driftTab'+tab).click()
        if tab=='Pending':
            page.locator('#driftPanelPending .impact-paths > summary').click()
            page.locator('#driftPanelPending .impact-path').first.click()
        report=page.locator('#driftPanel'+panel).evaluate(audit)
        assert report==dict(small=[],failures=[],overflow=False),(palette,theme,panel,report)
    assert state(page)==saved
    page.locator('#importFile').set_input_files({'name':'self.json','mimeType':'application/json','buffer':json.dumps(saved).encode()})
    expect(page.locator('#importPreview')).to_be_visible()
    page.locator('#backupBeforeImport').hover()
    report=page.locator('#importPanel').evaluate(audit)
    assert report==dict(small=[],failures=[],overflow=False),(palette,theme,'import',report)
    page.locator('#cancelImport').focus();page.keyboard.press('Enter')
    expect(page.locator('#importPreview')).to_be_hidden();assert state(page)==saved
    page.locator('#driftTabApproved').focus();page.keyboard.press('ArrowRight')
    expect(page.locator('#driftTabPending')).to_have_attribute('aria-selected','true')
    expect(page.locator('html')).to_have_attribute('data-motion','off')
