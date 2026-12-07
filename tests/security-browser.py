from pathlib import Path
from playwright.sync_api import sync_playwright
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from functools import partial
from threading import Thread
ROOT=Path(__file__).resolve().parents[1]; SHOTS=ROOT.parent/'packet-pulse-neon-shots'; SHOTS.mkdir(exist_ok=True); n=0
server=ThreadingHTTPServer(('127.0.0.1',0),partial(SimpleHTTPRequestHandler,directory=str(ROOT)))
Thread(target=server.serve_forever,daemon=True).start()
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);page=b.new_page(viewport={'width':1440,'height':900});errors=[];req=[];page.on('pageerror',lambda e:errors.append(str(e)));page.on('request',lambda r:req.append(r.url) if r.url.startswith(('http:','https:')) and not r.url.startswith('http://127.0.0.1:') else None);page.set_content((ROOT/'standalone.html').read_text());page.wait_for_selector('#missionMap svg')
 def ck(v,t):
  global n
  assert v,t;n+=1;print('PASS',t,flush=True)
 def click(s):page.locator(s).first.click(timeout=5000)
 def val(s):return page.evaluate(s)
 def shot(name):page.evaluate('scrollTo(0,0)');page.screenshot(path=str(SHOTS/('21-'+name+'.png')),animations='disabled')
 click('[data-launch=security]');ck(page.locator('#security').is_visible(),'Mission Control entry');ck(not val('lab.sec.enabled'),'default bypass');shot('gate')
 click('[data-sc-preset=isolate]');ck(val('lab.sec.enabled&&lab.sec.fallback==="deny"'),'isolation preset');click('#scPing');click('#scDrain');ck(val('Object.values(lab.probes).at(-1).status')=='timeout','actual ping denied');ck(val('lab.secCounts.deny')>0,'decision telemetry');shot('blocked');click('#scCapture');ck(page.locator('#analyzer').is_visible(),'open dropped root in analyzer');shot('capture')
 click('[data-view=security]');click('[data-sc-preset=dmz]');ck(val('lab.secRules.length')==2,'DMZ preset rules');click('#scTCP');click('#scDrain');ck(val('[...lab.connections.values()].at(-1)?.assembled.length')==512,'TCP actual bytes through DMZ');ck(val('lab.secCounts.established')>=1,'tracked handshake');shot('dmz')
 page.locator('#scRuleAction').select_option('deny');page.locator('#scRuleProtocol').select_option('TCP');page.locator('#scRulePort').fill('443');click('#scAdd');ck(val('lab.secRules.length')==3,'custom rule added');click('[data-sc-up="'+str(val('lab.secRules.at(-1).id'))+'"]');ck(val('lab.secRules[1].action')=='deny','rule order updated');click('[data-sc-rule="'+str(val('lab.secRules[1].id'))+'"]');ck(val('lab.secRules.length')==2,'delete rule');
 click('[data-sc-preset=open]');click('[data-sc-mode=audit]');page.locator('[data-sc-config=ids]').select_option('ids');page.locator('[data-sc-config=threshold]').fill('3');page.locator('[data-sc-config=threshold]').press('Tab');click('#scUDP');click('#scDrain');ck(val('lab.secCounts.alerts')>0,'IDS alert from real UDP');ck(val('[...lab.sockets.values()].find(s=>s.port===443).played')==8,'IDS permits data');click('[data-sc-audit="ARP/invalid"]');click('[data-sc-audit="DNS/invalid"]');ck(val('lab.secEvents.filter(e=>e.root===null&&e.alert).length')==2,'synthetic binding audits');shot('ids');page.locator('[data-sc-config=ids]').select_option('ips');click('#scUDP');click('#scDrain');ck(val('lab.secEvents.some(e=>e.reason.includes("IPS virtual"))'),'IPS actual drop');shot('ips')
 page.locator('[data-sc-config=ids]').select_option('off');click('[data-sc-mode=tunnel]');page.locator('#scText').fill('Private training 🌐');click('#scTunnel');page.wait_for_function('document.querySelector("#scNotice").textContent.includes("secure browser context")');ck(val('lab.secTunnels.size===0'),'insecure browser safely refuses encryption');shot('encrypted-controls')
 # Test-only cryptographic bridge: Chromium navigation is blocked in this sandbox, so use Python AES-GCM for UI transport testing.
 from cryptography.hazmat.primitives.ciphers.aead import AESGCM
 import os
 keys={}
 def newkey():
  token=str(len(keys)+1);keys[token]=AESGCM.generate_key(bit_length=256);return token
 def encrypt(k,iv,data):return list(AESGCM(keys[k]).encrypt(bytes(iv),bytes(data),None))
 def decrypt(k,iv,data):return list(AESGCM(keys[k]).decrypt(bytes(iv),bytes(data),None))
 page.expose_function('testNewKey',newkey);page.expose_function('testEncrypt',encrypt);page.expose_function('testDecrypt',decrypt)
 page.evaluate("""Object.defineProperty(crypto,'subtle',{value:{generateKey:()=>testNewKey(),encrypt:async(o,k,d)=>Uint8Array.from(await testEncrypt(k,Array.from(o.iv),Array.from(d))).buffer,decrypt:async(o,k,d)=>Uint8Array.from(await testDecrypt(k,Array.from(o.iv),Array.from(d))).buffer}})""")
 click('#scTunnel');page.wait_for_function('lab.secTunnels.size===1');click('#scDrain');click('#scDecrypt');page.wait_for_function('[...lab.secTunnels.values()].at(-1).status==="authenticated"');ck(val('[...lab.secTunnels.values()].at(-1).result')=='Private training 🌐','exact authenticated plaintext with test-only AES-GCM bridge');shot('encrypted');page.locator('#scTamper').check();click('#scTunnel');page.wait_for_function('lab.secTunnels.size===2');click('#scDrain');click('#scDecrypt');page.wait_for_function('[...lab.secTunnels.values()].at(-1).status==="authentication failed"');ck(val('[...lab.secTunnels.values()].at(-1).result') is None,'damaged ciphertext rejected with test-only bridge');shot('tamper');
 click('[data-sc-mode=gate]');click('[data-sc-preset=three]');ck(val('lab.nodes.DMZ.v===30&&lab.secRules.length===2'),'three-zone DMZ creates real host and policy');click('#scTCP');click('#scDrain');ck(val('[...lab.connections.values()].at(-1)?.assembled.length')==512,'actual TCP delivery to new DMZ service');shot('three-zone'); click('[data-view=home]');ck(page.locator('#mission').is_visible(),'return to shared Mission Control');shot('mission');click('[data-view=security]');page.set_viewport_size({'width':390,'height':844});ck(val('document.documentElement.scrollWidth<=innerWidth'),'mobile viewport width');shot('mobile');ck(not errors,'no runtime errors '+str(errors));ck(not req,'no external HTTP requests');print('TOTAL',n);b.close()
server.shutdown()
