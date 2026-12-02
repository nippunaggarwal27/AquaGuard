from playwright.sync_api import sync_playwright
from pathlib import Path
p=Path(__file__).resolve().parents[1]; app=p/'app'; logs=[]
html=(app/'index.html').read_text().replace('<link rel="stylesheet" href="style.css">','<style>'+(app/'style.css').read_text()+'</style>').replace('<script src="logic.js"></script><script src="app.js"></script>','<script>Object.defineProperty(window,"localStorage",{value:{getItem:k=>window.mem?.[k]||null,setItem:(k,v)=>{window.mem??={};window.mem[k]=v}}});</script><script>'+(app/'logic.js').read_text()+'</script><script>'+(app/'app.js').read_text()+'</script>')
def check(name,cond):
 assert cond,name
 logs.append('PASS '+name)
with sync_playwright() as w:
 b=w.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox']);page=b.new_page(viewport={'width':1366,'height':1100});errors=[];page.on('pageerror',lambda e:errors.append(str(e)));page.set_content(html)
 for i,s in enumerate(['Normal','Caution','Warning','Critical']):
  page.locator(f'[data-s="{i}"]').click();check('scenario '+s,page.locator('#status').inner_text()==s);page.screenshot(path=str(p/f'evidence/{s.lower()}.png'))
 page.locator('#trend').click();check('rising trend reason','Rising TDS trend' in page.locator('#reason').inner_text());page.locator('#ack').click();check('acknowledgement',page.locator('#ack').is_disabled());page.screenshot(path=str(p/'evidence/trend.png'))
 page.locator('#filter').select_option('Critical');check('status filter',page.locator('#history tr').count()==1);page.locator('#filter').select_option('All statuses');
 csv=page.evaluate('Aqua.csv(active())');(p/'evidence/demo_readings.csv').write_text(csv);check('CSV generation',len(csv.splitlines())==8);check('storage write (in-memory stub)',page.evaluate('JSON.parse(mem["aquaguard-m3-v1"]).length')==7)
 page.locator('#metric').select_option('ph');check('parameter chart',page.locator('#chart circle').count()==7)
 page.locator('#well').select_option('Well B');check('well isolation',page.locator('#history tr').count()==0);page.locator('#form button').click();check('manual provenance',page.locator('#source').input_value()=='Manual / unverified' and page.locator('#history tr').count()==1);page.locator('#source').select_option('Simulated');check('source isolation',page.locator('#history tr').count()==0)
 page.locator('#auto').click();page.wait_for_timeout(3200);page.locator('#auto').click();check('auto start and stop',page.locator('#history tr').count()==2);page.on('dialog',lambda d:d.accept());page.locator('#clear').click();check('scoped clear',page.locator('#history tr').count()==0);page.locator('#source').select_option('Manual / unverified');check('clear preserves manual data',page.locator('#history tr').count()==1)
 page.set_viewport_size({'width':390,'height':844});check('mobile viewport no page overflow',page.evaluate('document.documentElement.scrollWidth <= innerWidth'));check('no JS runtime errors',not errors);b.close()
(p/'evidence/browser-test-results.txt').write_text('Offline Chromium DOM checks using in-memory localStorage stub; actual reload persistence and download click not tested due browser policy.\n'+'\n'.join(logs)+f'\n{len(logs)} browser checks passed.\n');print('\n'.join(logs))
