from pathlib import Path
from playwright.sync_api import sync_playwright
import json
ROOT=Path(__file__).resolve().parents[1]; SHOTS=ROOT.parent/'packet-pulse-neon-shots'; SHOTS.mkdir(exist_ok=True);checks=0
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);page=b.new_page(viewport={'width':1440,'height':900},accept_downloads=True);errors=[];req=[]
 page.on('pageerror',lambda e:errors.append(e.stack));page.on('request',lambda r:req.append(r.url) if r.url.startswith(('http:','https:')) else None)
 page.set_content((ROOT/'standalone.html').read_text());page.wait_for_selector('#missionMap svg');
 def ck(v,t):
  global checks
  assert v,t;checks+=1;print('PASS',t,flush=True)
 def click(s):page.locator(s).first.click(timeout=5000)
 def val(s):return page.evaluate(s)
 def fill(id,v):page.locator('#'+id).fill(str(v))
 def select(id,v):page.locator('#'+id).select_option(str(v))
 def shot(n):page.evaluate('scrollTo(0,0)');page.screenshot(path=str(SHOTS/('freeform-'+n+'.png')),animations='disabled')
 click('[data-view=architecture]');click('#arBlank');ck(val('lab.arFreeform && Object.keys(lab.nodes).length===0'),'blank project has zero devices');ck(page.locator('#arPing').is_disabled(),'empty state disables ping');shot('blank')
 # UI device placement and cabling, no fixture for topology
 for id,kind,x,y,v in [('X','host',.18,.48,10),('G','router',.50,.48,10),('Y','host',.82,.48,20)]:
  fill('arId',id);select('arVlan',v);click('[data-ar-add='+kind+']');r=page.locator('#arSVG').bounding_box();page.mouse.click(r['x']+r['width']*x,r['y']+r['height']*y)
  ck(val('!!lab.nodes.'+id),'placed '+id)
 for a,z,v in [('X','G',10),('G','Y',20)]:
  select('arFrom',a);select('arTo',z);select('arCableVlan',v);click('#arConnect')
 click('#arDrain');ck(val('Object.keys(lab.links).length===2'),'two actual cables');
 for id,v,ip,g in [('X',10,'192.168.60.10','192.168.60.1'),('G',10,'192.168.60.1',''),('G',20,'172.18.4.1',''),('Y',20,'172.18.4.20','172.18.4.1')]:
  select('arPick',id);click('details:has(#arIPVlan) summary');select('arIPVlan',v);fill('arIPAddress',ip);fill('arIPPrefix',24);fill('arIPGateway',g);click('#arSetIP');ck(val(f'lab.addressConfig("{id}",{v},4).address')==ip,'configured '+id+' '+ip)
 click('#arDrain');select('arSrc','X');select('arDst','Y');click('#arPing');click('#arDrain');ck(val('Object.values(lab.probes).at(-1).status')=='reply','custom wire IPv4 ping');shot('routed')
 click('#arAnalyze');ck(page.locator('#analyzer').is_visible(),'actual packet capture opens');ck(val('lab.capture.records.some(r=>r.decoded.src==="192.168.60.10"&&r.decoded.dst==="172.18.4.20"&&r.decoded.icmp?.checksum)'),'capture real configured IPs');shot('capture')
 click('[data-view=architecture]');withdata=None
 with page.expect_download() as d:click('#arExport')
 data=json.loads(Path(d.value.path()).read_text());ck(data['freeform'] and len(data['nodes'])==3,'export freeform config');
 click('[data-view=services]');ck(page.locator('#services').is_visible(),'services opened without preset');select('svDnsServer','Y');ck(val('lab.serviceRoles.dns')=='Y','custom resolver selected');click('[data-sv-mode=NAT]');click('details:has(#svNatRouter) summary');select('svNatRouter','G');select('svNatInside','10');select('svNatOutside','20');click('#svNatApply');ck(val('lab.natConfig.router')=='G','configured NAT router');select('svInside','X');select('svOutside','Y');click('#svNatRun');page.wait_for_function('[...lab.services.values()].at(-1)?.status!=="pending"',timeout=10000);ck(val('[...lab.services.values()].at(-1).status')=='translated','custom NAT exchange');shot('nat');
 click('[data-view=wireless]');select('rfAddHost','X');click('#rfAttach');ck(val('lab.stations.some(s=>s.id==="X")'),'custom wireless station');shot('wireless')
 for view in ['home','fabric','tree','wire','analyzer','tcp','udp','performance','applications','foundations','architecture']:
  click('[data-view='+view+']');ck(page.locator('[data-view='+view+']').evaluate('(e)=>e.classList.contains("active")'),view+' accessible')
  if view=='home':shot('mission')
 click('#arDrain');select('arPick','G');click('#arDeleteNode');ck(val('!lab.nodes.G&&Object.keys(lab.links).length===0'),'delete router and dependent links');click('#arUndo');ck(val('!!lab.nodes.G&&Object.keys(lab.links).length===2'),'undo restores links');
 page.set_viewport_size({'width':390,'height':844});ck(val('document.documentElement.scrollWidth<=innerWidth'),'mobile width');shot('mobile');ck(not errors,'no runtime errors '+str(errors));ck(not req,'no external requests');print('TOTAL',checks);b.close()
