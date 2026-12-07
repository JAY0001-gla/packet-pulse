from playwright.sync_api import sync_playwright
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; SHOTS=ROOT.parent/'packet-pulse-neon-shots'; checks=0
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);page=b.new_page(viewport={'width':1440,'height':900});errors=[];requests=[]
 page.on('pageerror',lambda e:errors.append(str(e)));page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
 page.set_content((ROOT/'standalone.html').read_text());page.wait_for_function('window.lab && lab.arUndo')
 def check(c,n):
  global checks
  assert c,n
  checks+=1;print('PASS',n,flush=True)
 def click(s):page.locator(s).first.click(timeout=5000)
 def val(s):return page.evaluate(s)
 def shot(n):page.evaluate('window.scrollTo(0,0)');page.screenshot(path=str(SHOTS/f'architecture-{n}.png'),animations='disabled')
 val("""()=>{lab.addVlan(30,'Remote');lab.addVlan(100,'Transit');lab.arAddDevice('H5','host',30,780,222);lab.arAddDevice('SW5','switch',0,700,185);lab.arAddDevice('R5','router',0,580,40);lab.arAddCable('C5','H5','SW5',30);lab.arAddCable('C6','SW5','R5',30);lab.arAddCable('C7','R5','R',100);lab.arSetGeneral(true);lab.runAll()}""")
 click('[data-view="architecture"]');check(val('lab.arGeneral && lab.nodes.R5.kind==="router"'),'custom multi-router network exists');shot('custom-routed-network')
 page.locator('#arSrc').select_option('A');page.locator('#arDst').select_option('H5');click('#arTraceroute');click('#arDrain');check(val('lab.arTraceSession.rows.map(r=>r.hop).join(",")')=='R,R5,H5','three-hop returned traceroute');page.locator('#arTraceRows').scroll_into_view_if_needed();shot('custom-routed-trace')
 # All inherited views must still mount with custom devices and cables.
 for view in ['fabric','tree','wire','analyzer','udp','tcp','performance','services','applications','wireless','foundations']:
  click(f'[data-view="{view}"]');check(not errors,'custom topology renders '+view)
 click('[data-view="performance"]');check(page.locator('#pfLink option:text-is("C7")').count()==1,'new bottleneck selectable')
 click('[data-view="services"]');check(page.locator('#svDnsClient option:text-is("H5")').count()==1,'new DNS client selectable')
 click('[data-view="applications"]');click('[data-ax-mode="file"]');page.locator('#axSource').select_option('A');page.locator('#axTarget').select_option('H5');page.locator('#axSize').fill('1024');click('#axLaunch');click('#axFinish');check(val('Array.from(lab.apps.values()).at(-1).status')=='complete','actual custom-network file transfer from UI');check(val('(()=>{let t=Array.from(lab.apps.values()).at(-1);return t.received.length===1024&&t.received.every((b,i)=>b===t.file[i])})()'),'exact received file bytes');shot('custom-application');check(not errors,'no runtime errors');check(not requests,'no external requests');b.close()
print('TOTAL',checks)
