from pathlib import Path
from playwright.sync_api import sync_playwright
ROOT=Path(__file__).resolve().parents[1]; SHOTS=ROOT.parent/'packet-pulse-neon-shots'; SHOTS.mkdir(exist_ok=True)
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);page=b.new_page(viewport={'width':1440,'height':900}); errors=[]; req=[];page.on('pageerror',lambda e:errors.append(str(e)));page.on('request',lambda r:req.append(r.url) if r.url.startswith(('http:','https:')) else None);page.set_content((ROOT/'standalone.html').read_text());page.wait_for_selector('#missionMap svg');n=0
 def ck(v,name):
  global n
  assert v,name;n+=1;print('PASS',name,flush=True)
 def click(s):page.locator(s).first.click(timeout=5000)
 def val(s):return page.evaluate(s)
 def shot(name):page.evaluate('scrollTo(0,0)');page.screenshot(path=str(SHOTS/(name+'.png')),animations='disabled')
 ck(page.locator('#mission').is_visible(),'default mission control');ck(val('getComputedStyle(document.querySelector(".mission-operator-art")).backgroundImage.includes("data:image/webp")'),'offline embedded illustration');ck(val('document.documentElement.scrollWidth<=innerWidth'),'desktop width');shot('01-mission-control')
 click('#missionPing');page.wait_for_function('Object.values(lab.probes).at(-1)?.status==="reply"');click('#missionDrain');ck(val('lab.count.delivered>0'),'actual routed ping');ck(int(page.locator('#missionRX').inner_text())==val('lab.count.delivered'),'delivery counter matches engine');ck(page.locator('[data-mission-frame]').count()>0,'actual wire strip');shot('02-live-mission')
 click('[data-mission-frame]');ck(page.locator('#analyzer').is_visible(),'wire strip opens capture');ck(val('lab.capture.records.length>0'),'actual captured frames');shot('03-analyzer');click('[data-view=home]');t=val('lab.time');click('#missionBuild');ck(page.locator('#architecture').is_visible(),'builder shortcut');ck(val('lab.time')==t,'navigation preserves time');shot('04-builder');click('[data-view=home]');click('#missionOpenTCP');ck(page.locator('#tcp').is_visible(),'TCP shortcut');click('#tcDemo');click('#tcDrain');ck(val('[...lab.connections.values()][0].assembled.length')>0,'real TCP delivery');shot('05-tcp');click('[data-view=home]');ck(int(page.locator('#missionTCP').inner_text())==val('lab.tcpSegments.size'),'TCP metric matches engine');shot('06-transport-telemetry')
 for v in ['fabric','tree','wire','analyzer','udp','tcp','performance','services','applications','wireless','foundations','architecture']:
  click(f'[data-view={v}]');ck(val(f'document.querySelector("[data-view={v}]").classList.contains("active")'),v+' accessible')
 click('[data-view=wireless]');shot('07-wireless');click('[data-view=foundations]');shot('08-foundations');click('[data-view=home]');page.set_viewport_size({'width':390,'height':844});ck(val('document.documentElement.scrollWidth<=innerWidth'),'mobile width');shot('09-mobile');ck(not errors,'no page errors '+str(errors));ck(not req,'no external requests');b.close();print('TOTAL',n)
