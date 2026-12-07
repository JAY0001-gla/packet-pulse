from playwright.sync_api import sync_playwright
from pathlib import Path
import json, tempfile
ROOT=Path(__file__).resolve().parents[1]; SHOTS=ROOT.parent/'packet-pulse-neon-shots'; checks=0
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);page=b.new_page(viewport={'width':1440,'height':900},accept_downloads=True); errors=[];requests=[]
 page.on('pageerror',lambda e:errors.append(str(e)));page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None)
 page.set_content((ROOT/'standalone.html').read_text());page.wait_for_function('window.lab && lab.arUndo')
 def check(c,n):
  global checks
  assert c,n
  checks+=1;print('PASS',n,flush=True)
 def click(s):page.locator(s).first.click(timeout=5000)
 def val(s):return page.evaluate(s)
 def shot(n):page.evaluate('window.scrollTo(0,0)');page.screenshot(path=str(SHOTS/f'architecture-{n}.png'),animations='disabled')
 def select(id,v):page.locator('#'+id).select_option(str(v))
 def fill(id,v):page.locator('#'+id).fill(str(v))
 click('[data-view="architecture"]');check(page.locator('#architecture').is_visible(),'workbench visible');check(not page.locator('.workspace').is_visible(),'legacy workspace hidden');shot('initial')
 fill('arId','H5');click('[data-ar-add="host"]');r=page.locator('#arSVG').bounding_box();page.mouse.click(r['x']+r['width']*.18,r['y']+r['height']*.5);check(val('!!lab.nodes.H5'),'canvas placement');
 fill('arId','SW5');click('[data-ar-add="switch"]');page.mouse.click(r['x']+r['width']*.33,r['y']+r['height']*.42);check(val('!!lab.nodes.SW5'),'switch placement');
 select('arFrom','H5');select('arTo','SW5');click('#arConnect');select('arFrom','SW5');select('arTo','S1');click('#arConnect');check(val('lab.linksOf("H5").length===1 && lab.linksOf("SW5").length===2'),'cables patched');
 click('#arUndo');check(val('lab.linksOf("SW5").length===1'),'undo cable');click('#arRedo');check(val('lab.linksOf("SW5").length===2'),'redo cable');click('#arDrain');
 select('arSrc','H5');select('arDst','D');click('#arPing');click('#arDrain');check(val('Object.values(lab.probes).at(-1).status')=='reply','new host real routed ping');shot('custom-network');
 click('#arAnalyze');check(page.locator('#analyzer').is_visible(),'probe opens shared analyzer');click('[data-view="architecture"]');
 select('arPick','H5');fill('arHostNum',77);click('#arAddress');check(val('lab.getAddress("H5",4)')=='10.0.10.77','live address edit');
 select('arPickCable','L10');fill('arRate',128);fill('arLoss',100);click('#arApplyCable');check(val('lab.links.L10.arch.loss')==100,'link settings applied');click('#arDrain');select('arSrc','H5');select('arDst','D');click('#arPing');click('#arDrain');check(val('Object.values(lab.probes).at(-1).status')=='timeout','link loss affects traffic');shot('loss');
 with page.expect_download() as d:click('#arExport')
 data=json.loads(Path(d.value.path()).read_text());check(len(data['nodes'])==10,'JSON export');
 click('#arDeleteNode');check(val('!lab.nodes.H5'),'delete custom host');
 page.locator('#arFile').set_input_files({'name':'network.json','mimeType':'application/json','buffer':json.dumps(data).encode()});page.wait_for_function('!!lab.nodes.H5');check(val('lab.linksOf("H5").length===1'),'import restores topology');
 select('arPickCable','L10');fill('arLoss',0);click('#arApplyCable');click('#arDrain');
 page.locator('#arNeighbor').check();click('#arDrain');check(val('lab.arNeighbor'),'neighbor resolution toggle');page.locator('#arFragment').check();click('#arDrain');check(val('lab.arFragment'),'fragmentation toggle');
 select('arSrc','H5');select('arDst','D');select('arFamily',6);click('#arTraceroute');click('#arDrain');check(val('lab.arTraceSession.status')=='destination reached','IPv6 traceroute destination reached');check(val('lab.arTraceSession.rows.some(r=>r.hop==="R")'),'actual router hop returned');check(val('lab.capture.records.some(r=>r.decoded.service==="NDP")'),'NDP captured');check(page.locator('#arTraceRows button').count()>=2,'trace rows clickable');page.locator('#arTraceRows').scroll_into_view_if_needed();shot('traceroute');
 click('#arTraceRows button');check(page.locator('#analyzer').is_visible(),'trace opens shared capture');click('[data-view="udp"]');check(page.locator('#udSrc option[value="H5"],#udSrc option:text-is("H5")').count()>0,'custom endpoint available in UDP');click('[data-view="tcp"]');check(page.locator('#tcSource option:text-is("H5")').count()>0,'custom endpoint available in TCP');click('[data-view="applications"]');check(page.locator('#axSource option:text-is("H5")').count()>0,'custom endpoint available in applications');click('[data-view="architecture"]');
 click('#arFit');click('#arZoomIn');check(page.locator('.ar-foot').inner_text().endswith('125%'),'zoom changes viewport');click('#arFit');
 page.set_viewport_size({'width':390,'height':844});check(val('document.documentElement.scrollWidth<=innerWidth+1'),'mobile width');shot('mobile');
 check(not errors,'no page errors '+str(errors));check(not requests,'no HTTP requests');b.close()
print('TOTAL',checks)
