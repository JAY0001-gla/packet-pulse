from pathlib import Path
from playwright.sync_api import sync_playwright
import json
ROOT=Path(__file__).resolve().parents[1]
SHOTS=ROOT.parent/'packet-pulse-neon-shots';SHOTS.mkdir(exist_ok=True)
# Exercise every mission through its actual browser controls (not engine-only calls).
solutions={'line':['Manchester'],'crc':['Flip one bit'],'hamming':['One bit'],'capacity':['10 dB'],'arq':['sr'],'subnet':['/26'],'ethernet':['B'],'vlan':['Routing off','Routing on'],'stp':['RSTP'],'builder':['10'],'routing':['link-state','IPv6'],'capture':['IPv6'],'udp':['5500'],'tcp':['DATA loss'],'congestion':['reno'],'dns':['pulse.test'],'dhcp':['100–110'],'nat':['pat'],'http':['/'],'wifi':['32,16'],'wan':['WAN fiber'],'bgp':['a'],'cdn':['Fetch','/video'],'cloud':['CT02'],'iot':['2'],'firewall':['deny'],'snmp':['public'],'incident':['Ping','cable'],'cli':['no shutdown','ping D'],'privacy':['Block tracking'],'modulation':['QPSK'],'mux':['wdm'],'medium':['slotted'],'neighbor':['Live NDP'],'fragment':['Allow fragments'],'flow-control':['Pause reads','Resume reads'],'orbit':['35786 km'],'datacenter':['rr'],'sdn':['Install normal rule'],'coap':['Confirmable']}
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);q=b.new_page(viewport={'width':1440,'height':900});errors=[];requests=[];q.on('pageerror',lambda e:errors.append(str(e)));q.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None);q.set_content((ROOT/'standalone.html').read_text());q.wait_for_selector('#missionMap svg');q.locator('[data-view=learning]').click();n=0
 def click(sel):q.locator(sel).evaluate('(e)=>e.click()')
 for mid,opts in solutions.items():
  click('#lnAtlas');click('[data-ln-path=all]');click('[data-ln-mission='+mid+']');click('#lnLaunch')
  for opt in opts:
   click('[data-ln-choice='+json.dumps(opt,ensure_ascii=False)+']');click('#lnExecute')
   if q.locator('#lnDrain').count():click('#lnDrain')
   q.wait_for_function('!learning.run.pending',timeout=10000)
   assert not q.evaluate('learning.run.failure'),(mid,q.evaluate('learning.run.failure'))
  assert q.evaluate('learning.run.complete'),mid
  assert q.evaluate('(id)=>!!learning.record().done[id]',mid),mid
  n+=1;print('PASS',mid,flush=True)
  if mid in ['routing','cloud','coap','fragment','orbit','datacenter','sdn','neighbor']:
   q.evaluate('window.scrollTo(0,0)');q.screenshot(path=str(SHOTS/('28-'+mid+'.png')),animations='disabled')
 assert q.evaluate('Object.keys(learning.record().done).length')==40;n+=1;print('PASS all 40 recorded')
 click('#lnAchievements');assert q.locator('.ln-awards article.earned').count()==8;n+=1;print('PASS all achievements');q.evaluate('window.scrollTo(0,0)');q.screenshot(path=str(SHOTS/'28-all-clearance.png'),animations='disabled')
 assert not errors,errors;n+=1;print('PASS no runtime errors');assert not requests,requests;n+=1;print('PASS no external requests');print('TOTAL',n);b.close()
