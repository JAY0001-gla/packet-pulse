from pathlib import Path
from playwright.sync_api import sync_playwright
import hashlib,base64,json,re,os
ROOT=Path(__file__).resolve().parents[1]
SHOTS=ROOT/'docs/release-shots';SHOTS.mkdir(exist_ok=True)
html=(ROOT/'standalone.html').read_text()
script=re.search(r'<script type="module">(.*?)</script>',html,re.S).group(1)
hash=base64.b64encode(hashlib.sha256(script.encode()).digest()).decode()
policy=next(x['value'] for x in json.loads((ROOT/'vercel.json').read_text())['headers'][0]['headers'] if x['key']=='Content-Security-Policy')
# Header delivery cannot be tested on this sandbox; use equivalent meta policy for the standalone inline bundle.
# frame-ancestors is header-only, and the inline test module is allowed by its exact hash.
policy=policy.replace("script-src 'self'",f"script-src 'self' 'sha256-{hash}'").replace("; frame-ancestors 'none'",'')
html=html.replace('<meta charset="utf-8">',f'<meta charset="utf-8"><meta http-equiv="Content-Security-Policy" content="{policy}">')
checks=0
with sync_playwright() as p:
 b=p.chromium.launch(executable_path=os.environ.get('CHROMIUM_PATH','/usr/bin/chromium'),args=['--no-sandbox']); page=b.new_page(viewport={'width':1440,'height':900}); errors=[]; ext=[]
 page.on('pageerror',lambda e:errors.append(str(e)));page.on('request',lambda r:ext.append(r.url) if r.url.startswith(('http:','https:')) else None)
 page.evaluate('''()=>{const native=requestAnimationFrame;window.rafCount=0;window.requestAnimationFrame=function(cb){return native.call(window,t=>{window.rafCount++;cb(t)})}}''')
 page.set_content(html);page.wait_for_selector('#missionMap svg');
 def ck(ok,label):
  global checks
  assert ok,label;checks+=1;print('PASS',label,flush=True)
 def click(s):page.locator(s).first.click(timeout=6000)
 def val(s):return page.evaluate(s)
 def shot(name):page.evaluate('scrollTo(0,0)');page.screenshot(path=str(SHOTS/(name+'.png')),animations='disabled')
 ck('Jay Sharma' in page.title(),'Release title and author');ck(val('document.querySelector("meta[name=description]").content.includes("40 guided")'),'Release metadata');shot('mission-control')
 page.wait_for_timeout(300);a=val('rafCount');page.wait_for_timeout(300);ck(val('rafCount')==a,'Idle simulator schedules no recurring animation frames');
 click('#missionPing');
 for _ in range(100):
  if val('Object.values(lab.probes).at(-1)?.status==="reply"'):break
  page.wait_for_timeout(50)
 ck(val('lab.count.delivered>0'),'Actual packet delivered with strict standalone CSP');click('#missionDrain');page.wait_for_timeout(300);a=val('rafCount');page.wait_for_timeout(300);ck(val('rafCount')==a,'Paused playback cancels animation loop');
 click('#expExplore');ck(page.locator('.exp-card').count()==23,'All 23 workspaces indexed');shot('lab-atlas');page.keyboard.press('Escape');ck(not page.locator('#expDialog').is_visible(),'Keyboard closes modal');
 click('[data-view=architecture]');shot('network-builder');click('#expFocus');shot('canvas-focus');click('#expFocus');click('[data-view=learning]');shot('learning-universe');click('[data-view=journey]');shot('internet-journey');click('[data-view=wireless]');shot('wireless');click('[data-view=terminal]');shot('command-deck');
 click('[data-view=architecture]');click('#arBlank');ck(val('Object.keys(lab.nodes).length===0'),'Blank project can be created');
 for v in page.locator('#tabs [data-view]').evaluate_all('(es)=>es.map(e=>e.dataset.view)'):
  page.evaluate('(v)=>document.querySelector(`[data-view=${v}]`).click()',v);page.wait_for_timeout(25);ck(not errors,'Blank topology navigation: '+v)
 click('[data-view=home]');page.set_viewport_size({'width':390,'height':844});ck(val('document.documentElement.scrollWidth<=innerWidth'),'Mobile width');shot('mobile-mission');click('#expExplore');shot('mobile-atlas');ck(not errors,'No runtime exceptions');ck(not ext,'No external HTTP requests');print('TOTAL',checks);b.close()
