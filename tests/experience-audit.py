from pathlib import Path
from playwright.sync_api import sync_playwright
import sys,json
ROOT=Path(__file__).resolve().parents[1]; stage=sys.argv[1] if len(sys.argv)>1 else 'after'; dest=ROOT/'docs/part29-audit'/stage;dest.mkdir(parents=True,exist_ok=True)
views=['home','fabric','tree','wire','analyzer','udp','tcp','performance','services','applications','wireless','foundations','architecture','routing','global','security','backbone','cloud','iot','noc','terminal','journey','learning']
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);page=b.new_page(viewport={'width':1440,'height':900}); errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.set_content((Path(sys.argv[2]) if stage=="before" else ROOT/"standalone.html").read_text());page.wait_for_selector('#missionMap svg'); result=[]
 for size in [(1440,900),(768,1024),(390,844)]:
  page.set_viewport_size(dict(width=size[0],height=size[1]))
  for v in views:
   page.evaluate('(v)=>{if(v==="routing"){document.querySelector("[data-view=architecture]").click();document.querySelector("#arRoutingOpen")?.click();}else document.querySelector(`[data-view=${v}]`).click()}',v)
   if v=='routing' and not page.locator('#routing').is_visible():
    raise AssertionError("Routing workspace did not open")
   page.evaluate('scrollTo(0,0)');page.wait_for_timeout(35)
   d=page.evaluate('''()=>({width:document.documentElement.scrollWidth,viewport:innerWidth, height:document.documentElement.scrollHeight, active:document.body.className, overflowing:[...document.querySelectorAll('main *')].filter(e=>e.getBoundingClientRect().width>0&&e.getBoundingClientRect().right>innerWidth+2&&getComputedStyle(e).position!=='fixed'&&!e.closest('svg')&&!e.closest('#tabs')).slice(0,6).map(e=>e.id||e.className.toString().slice(0,80))})''');d.update(view=v,size=size); result.append(d);print(v,size,d['width'],d['overflowing'],flush=True)
   if size[0]==1440 or size[0]==390: page.screenshot(path=str(dest/f'{size[0]}-{v}.png'),animations='disabled')
 (dest/'audit.json').write_text(json.dumps({'checks':result,'errors':errors},indent=2));print('ERRORS',errors);b.close()
