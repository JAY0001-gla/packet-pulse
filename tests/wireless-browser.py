from playwright.sync_api import sync_playwright
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; SHOTS=ROOT.parent/'packet-pulse-neon-shots'; html=(ROOT/'standalone.html').read_text(); checks=0
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']); page=b.new_page(viewport={'width':1440,'height':900}); errors=[];requests=[]
 page.on('pageerror',lambda e:errors.append(str(e)));page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None);page.set_content(html);page.wait_for_function('window.lab && lab.rf');
 def check(c,n):
  global checks
  assert c,n
  checks+=1; print('PASS',n,flush=True)
 def click(s):page.locator(s).first.click(timeout=6000)
 def val(s):return page.evaluate(s)
 def text(s):return page.locator(s).inner_text()
 def fill(i,v):page.locator('#'+i).fill(str(v))
 def choose(i,v):page.locator('#'+i).select_option(str(v))
 def shot(n):
  page.evaluate('window.scrollTo(0,0); document.querySelector(".rf-controls .rf-pad").scrollTop=0; document.querySelector(".rf-inspector .rf-pad").scrollTop=0');page.screenshot(path=str(SHOTS/f'19-{n}.png'),animations='disabled')
 def reset():click('#reset')
 def mode(m):click(f'[data-rf-mode="{m}"]')
 def sel(s):click(f'#rfSelect [data-rf-select="{s}"]')
 def finish():click('#rfFinish')
 def slider(i,x):page.locator('#'+i).evaluate('(e,v)=>{e.value=v;e.dispatchEvent(new Event("input",{bubbles:true}))}',str(x))
 click('[data-view="wireless"]');check(page.locator('#wireless').is_visible(),'wireless workspace opens');check(not page.locator('.workspace').is_visible(),'legacy workspace hidden');check(val('lab.stations.every(s=>s.ap)'), 'four associated stations');check(not val('lab.rf.enabled'),'radio disabled by default');check(val('document.querySelector("#rfHeat").getContext("2d").getImageData(100,100,1,1).data[3]')==255,'actual calculated heatmap');shot('coverage')
 before=val('document.querySelector("#rfHeat").toDataURL()');click('[data-rf-heat="snr"]');check(before!=val('document.querySelector("#rfHeat").toDataURL()'),'SINR heatmap differs');click('[data-rf-heat="rate"]');check('Mbps' in text('#rfScaleHigh'),'rate legend');click('[data-rf-heat="off"]');check('active' in page.locator('[data-rf-heat="off"]').get_attribute('class'),'heatmap off');click('[data-rf-heat="rssi"]')
 sel('AP1');check(page.locator('#rfAPConfig').is_visible(),'AP configuration visible');choose('rfBand',5);check(val('lab.aps[0].band')==5 and val('lab.aps[0].channel')==36,'5 GHz band switches channels');choose('rfChannel',44);check(val('lab.aps[0].channel')==44,'channel configurable');slider('rfPower',15);check(val('lab.aps[0].power')==15,'transmit power changes');slider('rfLoad',75);check(val('lab.aps[0].load')==75,'channel load changes');click('#rfOnline');check(not val('lab.aps[0].online'),'radio power toggle');click('#rfOnline');choose('rfBand',2.4);choose('rfChannel',6);mode('spectrum');check(page.locator('.rf-spectrum-card').count()==2,'two spectrum band plots');check('100%' in text('.rf-overlap'),'cochannel overlap matrix');shot('spectrum');choose('rfChannel',1);check('0%' in text('.rf-overlap'),'nonoverlap reflected');mode('coverage')
 click('#rfAdd');check(val('lab.aps.length')==3,'add access point');click('#rfAdd');check(val('lab.aps.length')==4,'four AP maximum');reset();sel('A');fill('rfX',32);fill('rfY',16);click('#rfMove');check(val('lab.stations[0].ap')=='AP2','manual position triggers roaming');check(val('lab.stations[0].roams')==1,'roam counter');shot('roaming');reset();
 # Actual pointer drag on map
 node=page.locator('#rfOverlay [data-rf-select="A"]');box=node.bounding_box();page.mouse.move(box['x']+box['width']/2,box['y']+box['height']/2);page.mouse.down();page.mouse.move(box['x']+box['width']/2+105,box['y']+box['height']/2+20,steps=5);page.mouse.up();check(val('lab.stations[0].x')>8,'pointer drag moves station');
 choose('rfWall',1);slider('rfWallLoss',30);check(val('lab.walls[0].loss')==30,'wall attenuation adjustable');slider('rfExponent',3.2);check(val('lab.rf.exponent')==3.2,'path loss exponent adjustable');slider('rfNoise',-65);check(val('lab.rf.noise')==-65,'noise floor adjustable');shot('attenuation');reset();sel('A');click('#rfWalk');finish();check(val('lab.stations[0].x')==35,'scheduled walk reaches destination');check(val('lab.stations[0].roams')>=1,'scheduled mobility changes association');reset();
 # UDP and actual radio packets
 fill('rfCount',32);click('#rfUDP');page.wait_for_timeout(450);click('#play');check(val('lab.rfStats.sent')>0,'live UDP emits radio frames');shot('live-traffic');finish();check(val('[...lab.flows.values()].at(-1).sent')==32,'UDP sends configured workload');check(val('[...lab.flows.values()].map(f=>lab.stats(f.id).arrived).at(-1)')>0,'UDP arrives through overlay');check(val('lab.rfStats.sent===lab.rfStats.received+lab.rfStats.lost'),'radio frame conservation after drain');mode('airtime');check(page.locator('.rf-air-record').count()>0,'airtime records visible');shot('airtime');
 reset();mode('coverage');click('#rfTCP');finish();check(val('[...lab.connections.values()].length')==1,'TCP connection created');check(val('[...lab.connections.values()].at(-1).assembled.length')==8192,'TCP exact payload length over wireless');check(val('[...lab.connections.values()].at(-1).cc.algorithm')=='reno','TCP congestion engine active');shot('tcp-delivery');reset();
 click('#rfHidden');finish();check(val('lab.rfStats.collision')==2,'hidden terminals lose both frames');check(val('lab.radio.every(r=>r.status==="collision")'),'collision state on both transmissions');mode('airtime');shot('hidden-terminals');check(page.locator('.rf-air-record').count()==2,'collision events visible in airtime');click('.rf-air-record');check(page.locator('#analyzer').is_visible(),'radio capture opens Packet Analyzer');check(val('lab.capture.records.some(r=>r.reason.includes("Wireless collision"))'),'actual capture contains radio drop reason');page.screenshot(path=str(SHOTS/'19-analyzer.png'),animations='disabled');
 click('[data-view="wireless"]');reset();mode('coverage');sel('AP1');click('#rfOnline');sel('AP2');click('#rfOnline');click('#rfPing');finish();check(val('Object.values(lab.probes).at(-1).status')=='timeout','unassociated station cannot ping');check(val('lab.rfStats.lost')>0,'outage recorded');shot('outage');
 reset();click('#rfEnabled');click('[data-view="applications"]');check(page.locator('#applications').is_visible(),'application workspace remains accessible');check(val('lab.rf.enabled'),'radio remains enabled across workspaces');click('[data-view="wireless"]');check(val('lab.rf.enabled'),'wireless state preserved');
 page.set_viewport_size({'width':390,'height':844});page.wait_for_timeout(120);check(val('document.documentElement.scrollWidth<=innerWidth+2'),'mobile horizontal width');page.screenshot(path=str(SHOTS/'19-mobile.png'),animations='disabled');check(not errors,'no browser exceptions: '+str(errors));check(not requests,'no external HTTP requests');print(f'{checks} browser checks passed');b.close()
