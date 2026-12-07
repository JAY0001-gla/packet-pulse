from playwright.sync_api import sync_playwright
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; SHOTS=ROOT.parent/'packet-pulse-neon-shots'; html=(ROOT/'standalone.html').read_text(); checks=0
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']); page=b.new_page(viewport={'width':1440,'height':900},accept_downloads=True);errors=[];requests=[];page.on('pageerror',lambda e:errors.append(str(e)));page.on('request',lambda r:requests.append(r.url) if r.url.startswith(('http:','https:')) else None);page.set_content(html);page.wait_for_function('window.lab && lab.performanceConfig');
 def check(c,n):
  global checks
  assert c,n
  checks+=1;print('PASS',n,flush=True)
 def click(s):page.locator(s).first.click(timeout=5000)
 def val(s):return page.evaluate(s)
 def text(s):return page.locator(s).inner_text()
 def fill(i,v):page.locator('#'+i).fill(str(v))
 def shot(n):page.screenshot(path=str(SHOTS/f'16-{n}.png'),animations='disabled')
 def slider(i,v):page.locator('#'+i).evaluate('(e,v)=>{e.value=v;e.dispatchEvent(new Event("input"))}',v)
 def pause():
  if 'Pause' in text('#play'):click('#play')
 def advance(ms):
  val(f'lab.runUntil(lab.time+{ms},100000)');click('#step')
 def reset():click('#reset')
 def cval(expr):return val('(()=>{let c=[...lab.connections.values()][0];return '+expr+'})()')
 click('[data-view=performance]');check(page.locator('#performance').is_visible(),'workspace visible');check(not page.locator('.workspace').is_visible(),'old workspace hidden');check(val('!lab.performanceConfig.enabled'),'baseline bypass');check(text('#pfRateVal')=='256 kb/s','rate units');slider('pfRate',32);slider('pfCap',8);click('#pfRun');pause();advance(850);check(val('lab.connections.size===1&&lab.flows.size===1'),'simultaneous TCP and UDP workload');check(cval('c.cc.algorithm')=='reno','Reno enabled');check(cval('c.cc.cwnd')>=4*512,'initial/growing congestion window');check(val('lab.performanceConfig.enabled&&lab.performanceConfig.rate===32'),'rate applied to engine');check(val('lab.performancePorts.size===2'),'both directions present');check(page.locator('#pfChart svg path').count()>5,'real chart rendered');check(page.locator('#pfFlight svg').count()==1,'propagation visualization');check(page.locator('[data-pf-conn]').count()==1,'session selection');check(page.locator('[data-pf-port]').count()==2,'direction controls');click('[data-pf-port="D/D3"]');check('D → S3' in text('#pfFlight'),'direction changes propagation');click('[data-pf-port="S3/D3"]');
 # Find a queued packet deterministically; advance only a single event when needed.
 for _ in range(30):
  if page.locator('.pf-slot[data-pf-root]').count():break
  click('#step')
 check(page.locator('.pf-slot[data-pf-root]').count()>0,'live finite queue cells');click('.pf-slot[data-pf-root]');check('Frame bytes' in text('#pfInspect'),'queued packet inspection');shot('live-congestion');check(val('lab.performanceStats().queued>=0'),'queue stats');oldtime=val('lab.time');page.wait_for_timeout(200);check(val('lab.time')==oldtime,'pause freezes authoritative time');
 click('#pfDrain');check(cval('c.done && !c.error'),'Reno session completed');check(cval('c.assembled.length===c.total && c.assembled.every((b,i)=>b===c.data[i])'),'exact reassembly');check(cval('c.cc.fast>0'),'fast retransmit');check(cval('c.cc.history.some(h=>h.phase==="fast recovery")'),'Reno fast recovery');check(cval('c.cc.history.some(h=>h.phase==="congestion avoidance")'),'congestion avoidance');check(val('lab.capture.records.some(r=>r.decoded.tcp)&&lab.capture.records.some(r=>r.decoded.udp)'),'captured both transports');shot('reno-recovery');
 # Actual isolated comparison must leave network state unchanged.
 oldstate=val('JSON.stringify([lab.time,lab.connections.size,lab.capture.total,lab.pending.length])');click('#pfCompare');check(page.locator('#pfComparison').is_visible(),'comparison visible');check('RENO' in text('#pfComparison') and 'TAHOE' in text('#pfComparison'),'both algorithms displayed');check(text('#pfComparison').count('YES')==2,'both recover exact bytes');check(val('JSON.stringify([lab.time,lab.connections.size,lab.capture.total,lab.pending.length])')==oldstate,'comparison isolated');shot('reno-tahoe-comparison');click('#pfLive');check(not page.locator('#pfComparison').is_visible(),'return to live mode');
 # Enable priority and severe contention, view actual drops and shaping.
 reset();slider('pfRate',12);slider('pfCap',3);slider('pfShape',8);page.select_option('#pfPolicy','priority');page.select_option('#pfHigh','udp');page.select_option('#pfAlgo','tahoe');click('#pfRun');pause();advance(1300);check(val('lab.performanceConfig.policy==="priority"&&lab.performanceConfig.shape===8'),'priority and shaping applied');check(cval('c.cc.algorithm')=='tahoe','Tahoe enabled');check(val('lab.performanceStats().drops>0'),'actual queue overflow');check(val('lab.performanceStats().peak<=3'),'finite capacity enforced');check('shaped 64 kb/s' in text('#pfQueue'),'shaping visible');shot('priority-overflow');click('#pfDrain');check(val('lab.performancePorts.get("S3/D3").records.some(r=>r.proto==="udp")'),'priority served UDP');check(val('lab.performancePorts.get("S3/D3").records.some(r=>r.proto==="tcp")'),'TCP contends on same queue');shot('shaped-link');click('#pfOff');check(val('!lab.performanceConfig.enabled'),'disable bottleneck after drain');
 # Verify multiple sessions and navigation. 
 reset();slider('pfRate',64);slider('pfCap',12);slider('pfShape',0);page.select_option('#pfPolicy','weighted');page.select_option('#pfAlgo','reno');page.uncheck('#pfBackground');page.select_option('#pfFault','0');click('#pfRun');pause();click('#pfAdd');pause();check(val('lab.connections.size===2'),'second TCP connection');advance(700);check(page.locator('[data-pf-conn]').count()==2,'two live graphs selectable');click('[data-pf-conn="1"]');check('CONNECTION #1' in text('#pfInspect'),'connection selection works');shot('competing-flows');click('#pfDrain');check(val('[...lab.connections.values()].every(c=>c.done&&!c.error&&c.assembled.length===c.total)'),'competing flows complete');check(val('lab.performanceConfig.policy==="weighted"'),'weighted scheduler configured');click('[data-view=analyzer]');check(page.locator('#analyzer').is_visible(),'analyzer still available');click('[data-view=performance]');check(val('lab.connections.size===2'),'workspace switching preserves state');
 check(val('document.documentElement.scrollWidth<=1440'),'desktop no horizontal overflow');check(val('document.documentElement.scrollHeight<=920'),'desktop height compact');page.set_viewport_size({'width':390,'height':844});page.wait_for_timeout(200);check(val('document.documentElement.scrollWidth<=390'),'mobile no horizontal overflow');shot('mobile');check(not errors,'no page errors '+str(errors));check(not requests,'no external HTTP requests');b.close()
print(f'{checks} browser checks passed')
