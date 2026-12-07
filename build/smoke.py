import json,os
from playwright.sync_api import sync_playwright
ROOT=os.environ.get('WF_ROOT',os.path.dirname(os.path.dirname(os.path.abspath(__file__))));U='file://'+os.path.abspath(ROOT)+'/index.html'
R=[]
def ok(n,c):R.append(('PASS ' if c else 'FAIL ')+n)
with sync_playwright() as p:
  b=p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"]);pg=b.new_page(viewport={"width":1360,"height":900})
  errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('console',lambda m:m.type=='error' and errs.append(m.text))
  pg.goto(U);pg.wait_for_timeout(400)
  ok('app loads (header + v18.3)',pg.locator('.brand b').inner_text()=='Forever Companion' and pg.evaluate("SCHEMA")==18 and 'v18.3' in pg.locator('.ver').inner_text().lower())
  ok('character switcher shows 4 characters',pg.locator('#chars button').count()==4)
  for ch,key in [('pal','p'),('war','w'),('dru','d'),('mag','m')]:
    pg.keyboard.press(key);pg.wait_for_timeout(150)
    for i,t in enumerate(['home','build','level','gear','prof','news','lib'],1):
      pg.keyboard.press(str(i));pg.wait_for_timeout(120)
      n=pg.evaluate(f"document.querySelector('#t-{t}').innerText.trim().length")
      ok(f'{ch} tab {t} renders ({n} chars)',pg.evaluate("S.tab")==t and n>200)
    ok(f'{ch} Library shows Add-ons (ForeverAuras)',pg.locator('#t-lib #addons').count()==1 and 'ForeverAuras' in pg.locator('#addons').text_content())
  # autosave
  pg.keyboard.press('p');pg.locator('#slider').fill('27');pg.wait_for_timeout(700);pg.reload();pg.wait_for_timeout(400)
  ok('autosave: Paladin level 27 kept after reload',pg.evaluate("S.chars.pal.level")==27)
  def load(o):
    pg.keyboard.press('7');pg.fill('#paste',json.dumps(o));pg.click('#pasteload');pg.wait_for_timeout(250);return json.loads(pg.evaluate("localStorage.getItem('wowfc.save')"))
  o=json.load(open(ROOT+'/build/fixtures/save-v14-real.json'))
  pg.evaluate("localStorage.clear()");pg.reload();pg.wait_for_timeout(300)
  st=load(o)
  ok('v14 save → schema 18; Paladin and Warrior fields unchanged',st['schemaVersion']==18 and all(st['chars'][c].get(k)==o['chars'][c].get(k) for c in ['pal','war'] for k in o['chars'][c]))
  ok('v14 save → Druid reset rule applied (old plan kept)',st['chars']['dru'].get('talentsBeforeNov25')==o['chars']['dru']['talents'] and st['chars']['dru']['talents']=={})
  ok('v14 save → Mage added empty (level 1, no talents, no notes)',st['chars'].get('mag',{}).get('level')==1 and st['chars']['mag']['talents']=={} and st['chars']['mag']['notes']=='' and st['chars']['mag']['build']=='magA')
  v16=json.load(open(ROOT+'/build/fixtures/save-v16-from-v14.json'))
  pg.evaluate("localStorage.clear()");pg.reload();pg.wait_for_timeout(300)
  st6=load(v16)
  ok('v16 save → schema 18; Paladin, Warrior and Druid unchanged',st6['schemaVersion']==18 and all(st6['chars'][c]==v16['chars'][c] for c in ['pal','war','dru']))
  ok('v16 save → Mage added empty',st6['chars'].get('mag',{}).get('level')==1 and st6['chars']['mag']['talents']=={})
  v15=json.loads(json.dumps(v16));v15['schemaVersion']=15;v15['app']='15.0.0';v15['chars'].pop('mag',None)
  for c in ['pal','war','dru']: v15['chars'][c]['notes']='v15 note '+c
  pg.evaluate("localStorage.clear()");pg.reload();pg.wait_for_timeout(300)
  st2=load(v15)
  ok('v15 save → schema 18; notes, levels and talent plans unchanged',st2['schemaVersion']==18 and all(st2['chars'][c]['notes']=='v15 note '+c and st2['chars'][c]['level']==v15['chars'][c]['level'] and st2['chars'][c]['talents']==v15['chars'][c]['talents'] for c in ['pal','war','dru']))
  ok('v15 save → Mage added empty',st2['chars'].get('mag',{}).get('level')==1)
  # v17 save (all four characters filled) -> schema 18, nothing changed
  v17=json.loads(json.dumps(st6));v17['schemaVersion']=17;v17['app']='17.1.0'
  for c in ['pal','war','dru','mag']: v17['chars'][c]['notes']='v17 note '+c;v17['chars'][c]['level']=33
  v17['chars']['mag']['talents']={'Frost:Improved Frostbolt':5}
  pg.evaluate("localStorage.clear()");pg.reload();pg.wait_for_timeout(300)
  st7=load(v17)
  ok('v17 save → schema 18; all four characters unchanged',st7['schemaVersion']==18 and all(st7['chars'][c]==v17['chars'][c] for c in ['pal','war','dru','mag']))
  # Dec 7 tuning banners only on their own character
  pg.evaluate("localStorage.clear()");pg.reload();pg.wait_for_timeout(300)
  seen={}
  for ch,key in [('pal','p'),('war','w'),('dru','d'),('mag','m')]:
    pg.keyboard.press(key);pg.keyboard.press('1');pg.wait_for_timeout(200);seen[ch]=pg.locator('#deadlines').inner_text()
  ok('Dec 7 tuning banner: Paladin and Druid only, each its own',('Paladin tuning expected Mon Dec 7' in seen['pal']) and ('Bear tuning expected Mon Dec 7' in seen['dru']) and all('tuning expected Mon Dec 7' not in seen[c] for c in ['war','mag']) and 'Bear tuning' not in seen['pal'] and 'Paladin tuning' not in seen['dru'])
  # Mage autosave
  pg.evaluate("localStorage.clear()");pg.reload();pg.wait_for_timeout(300)
  pg.keyboard.press('m');pg.locator('#slider').fill('12');pg.wait_for_timeout(700);pg.reload();pg.wait_for_timeout(400)
  ok('autosave: Mage level 12 kept after reload',pg.evaluate("S.chars.mag.level")==12 and pg.evaluate("S.ch")=='mag')
  # Pouch banner
  pg.keyboard.press('1');pg.wait_for_timeout(200)
  dl=pg.locator('#deadlines').inner_text()
  ok('Pouch banner active with no-date label', 'removed in early December' in dl and 'no exact date' not in dl and 'Dec 1' not in dl.split('Ended or now live')[0])
  ok('no page errors '+str(errs[:2]),not errs)
  b.close()
print('\n'.join(R));print(f"{sum(r.startswith('PASS') for r in R)}/{len(R)} smoke tests passed")
