import os
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
 browser=p.chromium.launch()
 page=browser.new_page(); errors=[]; page.on('pageerror',lambda e: errors.append(str(e))); page.goto(os.environ.get('BRIEFREADY_URL','http://127.0.0.1:8010').rstrip('/') + '/#analysis')
 page.locator('#demo').click();page.locator('#analyze').click();page.wait_for_selector('#requirements .req');page.locator('[data-tab=clarify]').click();assert page.locator('#graph .graph-edge').count()>0
 page.locator('[data-tab=brief]').click();page.locator('#reviewed').check();page.locator('#baseline').click();page.locator('#compare').click();page.wait_for_selector('#changes .req')
 for row in page.locator('#changes .req').all():
  title=row.locator('strong').inner_text(); row.locator('select').select_option('Scope expansion' if title in ['Customer authentication','Shopping cart','Online payments'] else 'Included revision')
 page.locator('[data-tab=price]').click()
 for row in page.locator('#prices .price-row').all():
  cb=row.locator('input[type=checkbox]');
  if cb.is_enabled():cb.check()
 page.locator('#calculate').click();page.wait_for_selector('#quote .quote');assert '46,000' in page.locator('#quote').inner_text(),page.locator('#quote').inner_text()
 page.on('dialog',lambda d:d.accept());page.locator('#approveChange').click();page.wait_for_selector('#versions .req');assert page.locator('#versions .req').count()==2
 page.reload();page.locator('[data-tab=history]').click();assert page.locator('#versions .req').count()==2
 assert not errors,errors
 browser.close();print('Browser smoke test passed: sample, analysis, graph, baseline, change, INR 46000 quote, approval, reload')
