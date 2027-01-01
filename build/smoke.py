import json,os,re
from playwright.sync_api import sync_playwright
ROOT=os.environ.get('WF_ROOT',os.path.dirname(os.path.dirname(os.path.abspath(__file__))));U='file://'+os.path.abspath(ROOT)+'/index.html'
R=[]
X=lambda d:{k:v for k,v in d.items() if k!='armory'}
A0={'region':'us','name':'','lastUpdated':None,'profs':[]}
def ok(n,c):R.append(('PASS ' if c else 'FAIL ')+n)
with sync_playwright() as p:
  b=p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"]);pg=b.new_page(viewport={"width":1360,"height":900})
  errs=[];pg.on('pageerror',lambda e:errs.append(str(e)));pg.on('console',lambda m:m.type=='error' and errs.append(m.text))
  pg.goto(U);pg.wait_for_timeout(400)
  ok('app loads (header + v19.4)',pg.locator('.brand b').inner_text()=='Forever Companion' and pg.evaluate("SCHEMA")==19 and 'v19.4' in pg.locator('.ver').inner_text().lower())
  ok('no talent-source disclaimer in the app','Talent text:' not in pg.content() and 'no claim of a live server scrape' not in pg.content() and 'Snapshot retrieved' not in pg.content() and 'Export generated' not in pg.locator('#evsnap').inner_text())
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
  ok('v14 save → schema 19; Paladin and Warrior fields unchanged',st['schemaVersion']==19 and all(st['chars'][c].get(k)==o['chars'][c].get(k) for c in ['pal','war'] for k in o['chars'][c]))
  ok('v14 save → Druid reset rule applied (old plan kept)',st['chars']['dru'].get('talentsBeforeNov25')==o['chars']['dru']['talents'] and st['chars']['dru']['talents']=={})
  ok('v14 save → Mage added empty (level 1, no talents, no notes)',st['chars'].get('mag',{}).get('level')==1 and st['chars']['mag']['talents']=={} and st['chars']['mag']['notes']=='' and st['chars']['mag']['build']=='magA')
  v16=json.load(open(ROOT+'/build/fixtures/save-v16-from-v14.json'))
  pg.evaluate("localStorage.clear()");pg.reload();pg.wait_for_timeout(300)
  st6=load(v16)
  ok('v16 save → schema 19; Paladin, Warrior and Druid unchanged',st6['schemaVersion']==19 and all(X(st6['chars'][c])==X(v16['chars'][c]) for c in ['pal','war','dru']))
  ok('v16 save → Mage added empty',st6['chars'].get('mag',{}).get('level')==1 and st6['chars']['mag']['talents']=={})
  v15=json.loads(json.dumps(v16));v15['schemaVersion']=15;v15['app']='15.0.0';v15['chars'].pop('mag',None)
  for c in ['pal','war','dru']: v15['chars'][c]['notes']='v15 note '+c
  pg.evaluate("localStorage.clear()");pg.reload();pg.wait_for_timeout(300)
  st2=load(v15)
  ok('v15 save → schema 19; notes, levels and talent plans unchanged',st2['schemaVersion']==19 and all(st2['chars'][c]['notes']=='v15 note '+c and st2['chars'][c]['level']==v15['chars'][c]['level'] and st2['chars'][c]['talents']==v15['chars'][c]['talents'] for c in ['pal','war','dru']))
  ok('v15 save → Mage added empty',st2['chars'].get('mag',{}).get('level')==1)
  # v17 save (all four characters filled) -> schema 19, nothing changed
  v17=json.loads(json.dumps(st6));v17['schemaVersion']=17;v17['app']='17.1.0'
  for c in ['pal','war','dru','mag']: v17['chars'][c]['notes']='v17 note '+c;v17['chars'][c]['level']=33
  v17['chars']['mag']['talents']={'Frost:Improved Frostbolt':5}
  pg.evaluate("localStorage.clear()");pg.reload();pg.wait_for_timeout(300)
  st7=load(v17)
  ok('v17 save → schema 19; all four characters unchanged',st7['schemaVersion']==19 and all(X(st7['chars'][c])==X(v17['chars'][c]) for c in ['pal','war','dru','mag']))
  # v19: schema 18 save -> 19 with nothing lost, each character gets an empty Armory profile
  v18=json.loads(json.dumps(st7));v18['schemaVersion']=18;v18['app']='18.3.0'
  for c in ['pal','war','dru','mag']: v18['chars'][c].pop('armory',None);v18['chars'][c]['notes']='v18 note '+c
  v18['chars']['pal']['level']=28;v18['chars']['war']['level']=21
  pg.evaluate("localStorage.clear()");pg.reload();pg.wait_for_timeout(300)
  s18=load(v18)
  ok('v18 save → schema 19; all four characters unchanged apart from the new profile',s18['schemaVersion']==19 and all(X(s18['chars'][c])==v18['chars'][c] for c in ['pal','war','dru','mag']))
  ok('v18 save → each character has its own empty Armory profile (US)',all(s18['chars'][c]['armory']==A0 for c in ['pal','war','dru','mag']))
  # profile: pasted Armory link on the Paladin only
  pg.keyboard.press('p');pg.keyboard.press('1');pg.wait_for_timeout(200)
  pg.fill('#arname','https://worldofwarcraft.blizzard.com/en-us/forever/us/armory?q=Aragon+Pugger');pg.click('#arsave');pg.wait_for_timeout(250)
  a=pg.evaluate("S.chars.pal.armory")
  ok('Armory link → name "Aragon Pugger", region US',a['name']=='Aragon Pugger' and a['region']=='us' and a['lastUpdated'])
  ok('Open on Armory link points at the official search',pg.get_attribute('#aropen','href')=='https://worldofwarcraft.blizzard.com/en-us/forever/us/armory?q=Aragon+Pugger' and pg.get_attribute('#aropen','target')=='_blank')
  ok('Character page link uses the realm-free slug',pg.get_attribute('#arpage','href')=='https://worldofwarcraft.blizzard.com/en-us/forever/us/armory/character/aragon-pugger')
  pg.fill('#arname','https://worldofwarcraft.blizzard.com/en-gb/forever/eu/armory/character/daxan-windfury');pg.keyboard.press('Enter');pg.wait_for_timeout(250)
  ok('character-page link and Enter key → "Daxan Windfury", EU',pg.evaluate("S.chars.pal.armory.name")=='Daxan Windfury' and pg.evaluate("S.chars.pal.armory.region")=='eu')
  pg.fill('#arname','https://example.com/x?q=Bob');pg.click('#arsave');pg.wait_for_timeout(200)
  ok('non-Blizzard link refused with a message, name kept',pg.locator('#arerr').count()==1 and pg.evaluate("S.chars.pal.armory.name")=='Daxan Windfury')
  pg.select_option('#arreg','us');pg.fill('#arname','  aragon   pugger ');pg.click('#arsave');pg.wait_for_timeout(250)
  ok('typed name normalised → "Aragon Pugger", US; error cleared',pg.evaluate("S.chars.pal.armory.name")=='Aragon Pugger' and pg.evaluate("S.chars.pal.armory.region")=='us' and pg.locator('#arerr').count()==0)
  pg.fill('#arlv','28');pg.keyboard.press('Enter');pg.wait_for_timeout(250)
  ok('profile level 28 sets the main level and slider',pg.evaluate("S.chars.pal.level")==28 and pg.input_value('#slider')=='28' and pg.inner_text('#lvnum')=='28')
  pg.click('[data-arq="30"]');pg.wait_for_timeout(200);pg.click('[data-arstep="-1"]');pg.wait_for_timeout(200);pg.click('[data-arstep="-1"]');pg.wait_for_timeout(200)
  ok('quick level 30 then −1 −1 → 28',pg.evaluate("S.chars.pal.level")==28)
  pg.click('#aradd');pg.wait_for_timeout(200);pg.fill('.arpn[data-ari="0"]','Mining');pg.keyboard.press('Tab');pg.select_option('.arpm[data-ari="0"]','225');pg.fill('.arps[data-ari="0"]','138');pg.keyboard.press('Tab')
  pg.click('#aradd');pg.wait_for_timeout(200);pg.fill('.arpn[data-ari="1"]','Blacksmithing');pg.keyboard.press('Tab');pg.select_option('.arpm[data-ari="1"]','150');pg.fill('.arps[data-ari="1"]','999');pg.keyboard.press('Tab');pg.wait_for_timeout(500)
  pr=pg.evaluate("S.chars.pal.armory.profs")
  ok('Paladin professions saved (skill capped at its max)',pr==[{'name':'Mining','skill':138,'max':225},{'name':'Blacksmithing','skill':150,'max':150}])
  pg.reload();pg.wait_for_timeout(400)
  sv=json.loads(pg.evaluate("localStorage.getItem('wowfc.save')"))
  ok('profile kept in wowfc.save after reload',sv['chars']['pal']['armory']['name']=='Aragon Pugger' and sv['chars']['pal']['level']==28 and len(sv['chars']['pal']['armory']['profs'])==2)
  ok('other characters\' profiles untouched',all(sv['chars'][c]['armory']==A0 for c in ['war','dru','mag']))
  pg.keyboard.press('w');pg.keyboard.press('1');pg.wait_for_timeout(200)
  ok('Warrior Home shows no Paladin profile data',pg.input_value('#arname')=='' and 'Aragon' not in pg.inner_text('#homearmory') and 'Mining' not in pg.inner_text('#homearmory'))
  with pg.expect_download() as dl: pg.keyboard.press('e')
  ex=json.load(open(dl.value.path()))
  ok('export includes the profiles',ex['schemaVersion']==19 and ex['chars']['pal']['armory']['name']=='Aragon Pugger' and ex['chars']['pal']['armory']['profs'][0]['name']=='Mining')
  pg.evaluate("localStorage.clear()");pg.reload();pg.wait_for_timeout(300)
  im=load(ex)
  ok('import restores the profiles',im['chars']['pal']['armory']==ex['chars']['pal']['armory'] and im['chars']['pal']['level']==28)
  # Dec 7 tuning banners only on their own character
  pg.evaluate("localStorage.clear()");pg.reload();pg.wait_for_timeout(300)
  seen={}
  for ch,key in [('pal','p'),('war','w'),('dru','d'),('mag','m')]:
    pg.keyboard.press(key);pg.keyboard.press('1');pg.wait_for_timeout(200);seen[ch]=pg.locator('#deadlines').inner_text()
  pg.evaluate("window.__FC_NOW='2027-01-01T17:00:00Z'");pg.reload();pg.wait_for_timeout(300)
  seen={}
  for ch,key in [('pal','p'),('war','w'),('dru','d'),('mag','m')]:
    pg.keyboard.press(key);pg.keyboard.press('1');pg.wait_for_timeout(200);seen[ch]=pg.locator('#deadlines').inner_text()
  ok('Dec 15 tuning banners gone after going live',all('tuning coming Tue Dec 15' not in seen[c] for c in seen))
  ok('this week\'s event banners show for all characters',all('Darkspear Islands' in seen[c] and 'Sun Dec 27' not in seen[c].split('Ended or now live')[0] and 'Warsong Gulch Call to Arms' not in seen[c].split('Ended or now live')[0] and 'Next Arathi Basin Call to Arms' in seen[c] for c in seen))
  ok('expired Dec 13 and Dec 20 fishing banners gone',all('Sun Dec 13' not in seen[c].split('Ended or now live')[0] and 'Sun Dec 20' not in seen[c].split('Ended or now live')[0] for c in seen))
  ok('expired Dec 15–22 Arathi Basin banner gone',all('Arathi Basin Call to Arms: Dec 15' not in seen[c].split('Ended or now live')[0] for c in seen))
  ok('event banners show for all characters',all('Darkspear Islands' in seen[c] and 'Feast of Winter Veil' in seen[c] for c in seen))
  ok('Dec 7 tuning banners gone',all('tuning expected Mon Dec 7' not in seen[c] for c in seen))
  pg.evaluate("delete window.__FC_NOW")
  # Mage autosave
  pg.evaluate("localStorage.clear()");pg.reload();pg.wait_for_timeout(300)
  pg.keyboard.press('m');pg.locator('#slider').fill('12');pg.wait_for_timeout(700);pg.reload();pg.wait_for_timeout(400)
  ok('autosave: Mage level 12 kept after reload',pg.evaluate("S.chars.mag.level")==12 and pg.evaluate("S.ch")=='mag')
  # Pouch banner
  pg.keyboard.press('1');pg.wait_for_timeout(200)
  dl=pg.locator('#deadlines').inner_text()
  ok('Pouch banner active with no-date label', 'removed in early December' in dl and 'no exact date' not in dl and not re.search(r'Dec 1\b',dl.split('Ended or now live')[0]))
  # play-order highlight: no full re-render, ring exists and moves
  pg.evaluate("localStorage.clear()");pg.reload();pg.wait_for_timeout(400)
  pg.keyboard.press('p');pg.keyboard.press('2');pg.wait_for_timeout(250)
  pg.click('#play');pg.wait_for_timeout(80)
  pg.evaluate("document.getElementById('treecard').dataset.alive='1'")
  pg.wait_for_timeout(400)
  t1=pg.evaluate("({alive:document.getElementById('treecard').dataset.alive,on:document.getElementById('playring').classList.contains('on'),tr:document.getElementById('playring').style.transform,t:playCur&&playCur.t})")
  ok('play order: treecard not replaced and highlight ring is on',t1['alive']=='1' and t1['on'] and t1['tr'].startswith('translate'))
  pg.wait_for_timeout(1500)
  t2=pg.evaluate("({alive:document.getElementById('treecard').dataset.alive,tr:document.getElementById('playring').style.transform,cur:document.querySelectorAll('.ordlist .playcur').length,t:playCur&&playCur.t})")
  ok('play order: highlight ring moved to the next talent',t2['alive']=='1' and t2['t'] and t2['t']!=t1['t'] and t2['tr']!=t1['tr'] and t2['cur']==1)
  pg.click('#play');pg.wait_for_timeout(150)
  ok('play order: pause keeps the ring without rebuilding the page',pg.evaluate("document.getElementById('treecard').dataset.alive")=='1' and pg.evaluate("document.getElementById('playring').classList.contains('on')"))
  ok('no page errors '+str(errs[:2]),not errs)
  b.close()
print('\n'.join(R));print(f"{sum(r.startswith('PASS') for r in R)}/{len(R)} smoke tests passed")
