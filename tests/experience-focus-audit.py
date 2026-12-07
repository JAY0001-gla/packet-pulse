from pathlib import Path
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]; n=0
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);page=b.new_page(viewport={'width':1440,'height':900}); errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.set_content((ROOT/'standalone.html').read_text());page.wait_for_selector('#missionMap svg');
 for v in ['fabric','tree','wire','analyzer','udp','tcp','performance','services','applications','wireless','foundations','architecture','routing','global','security','backbone','cloud','iot','noc','terminal','journey']:
  page.evaluate('(v)=>{if(v==="routing"){document.querySelector("[data-view=architecture]").click();document.querySelector("#arRoutingOpen").click();}else document.querySelector(`[data-view=${v}]`).click()}',v)
  page.locator('#expFocus').click();g=page.locator('.exp-focused');assert g.count()==1,v;assert g.locator(':scope > :nth-child(2)').is_visible(),v;assert not g.locator(':scope > :first-child').is_visible(),v;assert page.evaluate('document.documentElement.scrollWidth<=innerWidth'),v
  page.locator('#expFocus').click();assert not page.locator('.exp-focused').count(),v;n+=1;print('PASS focus and restore',v,flush=True)
 page.locator('[data-view=home]').click();assert not page.locator('#expFocus').is_visible();page.locator('#missionMap svg [data-node]').first.focus();page.keyboard.press('Enter');assert page.locator('.workspace').is_visible();n+=1;print('PASS topology keyboard activation',flush=True);assert not errors,errors;print('TOTAL',n);b.close()
