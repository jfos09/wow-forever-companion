# v17.1: viewport-width check. document/body scrollWidth must be <= viewport width
# on every tab, every character, at 1280 and 390 (plus 1440 desktop).
import os
from playwright.sync_api import sync_playwright
ROOT=os.environ.get('WF_ROOT',os.path.dirname(os.path.dirname(os.path.abspath(__file__))));U='file://'+os.path.abspath(ROOT)+'/index.html'
tabs=['home','build','level','gear','prof','news','lib']
n=0;bad=[]
with sync_playwright() as p:
  b=p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
  for w,h in [(1440,900),(1280,800),(390,844)]:
    pg=b.new_page(viewport={"width":w,"height":h});pg.goto(U);pg.wait_for_timeout(400)
    for ch,key in [('pal','p'),('war','w'),('dru','d'),('mag','m')]:
      pg.keyboard.press(key);pg.wait_for_timeout(120)
      for i,t in enumerate(tabs,1):
        pg.keyboard.press(str(i));pg.wait_for_timeout(150)
        r=pg.evaluate("({sw:document.documentElement.scrollWidth,bw:document.body.scrollWidth,iw:window.innerWidth,hdr:Math.round(document.querySelector('header').getBoundingClientRect().height),rows:[...new Set([...document.querySelectorAll('#chars .char')].map(e=>Math.round(e.getBoundingClientRect().top)))].length})")
        n+=1
        ok=r['sw']<=r['iw'] and r['bw']<=r['iw']
        if not ok: bad.append((w,ch,t,r))
        print(('PASS ' if ok else 'FAIL ')+f'{w}px {ch} {t}: scrollWidth {max(r["sw"],r["bw"])} <= {r["iw"]}; header {r["hdr"]}px; switcher rows {r["rows"]}')
    pg.close()
  b.close()
print(f'{n-len(bad)}/{n} viewport-width checks passed')
raise SystemExit(1 if bad else 0)
