from pathlib import Path
from playwright.sync_api import sync_playwright
from PIL import Image,ImageChops,ImageStat
import json, traceback
root=Path('dist').resolve(); PAGES=json.loads((root/'manifest.js').read_text().removeprefix('window.PAGES=').removesuffix(';'))
sizes=[(1920,1080),(1440,900),(1280,800),(1024,768),(768,1024),(390,844)]
checks=[]; interactions=[]; errors=[]
def check(name,fn):
 try: fn();interactions.append({'test':name,'pass':True})
 except Exception as e: interactions.append({'test':name,'pass':False,'error':str(e)[:500]})
def assert_(v,msg='Assertion failed'):
 if not v: raise AssertionError(msg)
def test_browser():
 with sync_playwright() as pw:
  b=pw.chromium.launch(headless=True,executable_path='/usr/bin/chromium',args=['--no-sandbox','--disable-dev-shm-usage','--allow-file-access-from-files'])
  page=b.new_page()
  page.on('pageerror',lambda e: errors.append(str(e)))
  for p in PAGES:
   for w,h in sizes:
    page.set_viewport_size({'width':w,'height':h})
    page.goto((root/p['route']).as_uri(),wait_until='domcontentloaded')
    page.evaluate('document.fonts.ready')
    dims=page.evaluate('({w:document.documentElement.scrollWidth,h:document.documentElement.scrollHeight,iw:innerWidth,ih:innerHeight,title:document.title,buttons:document.querySelectorAll("button").length})')
    output=root/'assets'/f"{p['slug']}-{w}x{h}.png"
    page.screenshot(path=str(output),animations='disabled')
    row={'page':p['slug'],'viewport':f'{w}x{h}','loaded':dims['buttons']>0,'horizontal_overflow':dims['w']>w,'buttons':dims['buttons'],'screenshot':str(output.relative_to(root))}
    if w==1440:
     a=Image.open(root/p['baseline']).convert('RGB'); c=Image.open(output).convert('RGB')
     if a.size==c.size:
      d=ImageChops.difference(a,c); avg=sum(ImageStat.Stat(d).mean)/(3*255)
      row['previous_reconstruction_mean_rgb_difference_pct']=round(avg*100,3)
    checks.append(row)
   print(p['slug'],flush=True)
  page.set_viewport_size({'width':1440,'height':900})
  def goto(slug):page.goto((root/(slug+'.html')).as_uri());page.wait_for_timeout(100)
  def home_theme():
   goto('chat-home');page.get_by_role('button',name='Toggle theme').click();assert_(page.locator('html').get_attribute('data-theme')=='dark');page.get_by_role('button',name='Toggle theme').click()
  check('Home theme toggle',home_theme)
  def home_collapse():
   goto('chat-home');page.get_by_role('button',name='Hide sidebar').click();assert_(page.locator('.shell').evaluate('(e)=>e.classList.contains("collapsed")'))
  check('Home collapse sidebar',home_collapse)
  def home_stream():
   goto('chat-home');page.locator('#prompt').fill('Test local mock');page.get_by_role('button',name='Send message').click();page.wait_for_timeout(2200);assert_(page.locator('.activity summary').inner_text().startswith('Completed'));assert_('Demo complete' in page.locator('.agent-output').inner_text())
  check('Home simulated stream',home_stream)
  def home_stop():
   goto('chat-home');page.locator('#prompt').fill('Stop test');page.get_by_role('button',name='Send message').click();page.get_by_role('button',name='Stop').click();page.wait_for_timeout(100);assert_('Cancelled' in page.locator('.activity summary').inner_text())
  check('Home cancel simulated stream',home_stop)
  def search_plugins():
   goto('plugins');page.get_by_role('searchbox',name='Search plugins').fill('Gmail');assert_(page.locator('.plugin-card').count()==1)
  check('Plugin search',search_plugins)
  def filter_space():
   goto('space');page.get_by_role('button',name='Grid view').click();assert_(page.locator('.file-card').count()>0)
  check('Space grid view',filter_space)
  def settings_toggle():
   goto('settings-general');a=page.get_by_role('switch').first;before=a.get_attribute('aria-checked');a.click();assert_(a.get_attribute('aria-checked')!=before)
  check('General local settings toggle',settings_toggle)
  def settings_keyboard():
   goto('settings-keyboard');page.get_by_role('searchbox',name='Search keyboard shortcuts').fill('sidebar');assert_(page.locator('.settings-row').count()>0)
  check('Keyboard shortcut filter',settings_keyboard)
  def desktop_disclosure():
   goto('desktop');d=page.locator('.activity').last;d.locator('summary').click();assert_(d.get_attribute('open') is not None)
  check('Desktop expandable activity',desktop_disclosure)
  def desktop_stream():
   goto('desktop');page.locator('#prompt').fill('Mock run');page.locator('#send').click();page.wait_for_timeout(500);assert_(page.locator('.turn').count()>=3)
  check('Desktop simulated command run',desktop_stream)
  def responsive():
   goto('responsive');page.locator('button[data-w="390"]').click();assert_(page.locator('#preview').get_attribute('width')=='390')
  check('Responsive frame selection',responsive)
  def dashboard():
   goto('index');assert_(page.locator('.card').count()==14);page.locator('.card').first.get_by_text('Open website').click();assert_('chat-home.html' in page.url)
  check('Dashboard navigation',dashboard)
  def compare_page():
   goto('compare');assert_(page.locator('#open').get_attribute('href')=='chat-home.html');assert_(page.locator('#live').get_attribute('src')=='chat-home.html')
  check('Comparison screenshot and link',compare_page)
  b.close()
try:test_browser()
finally:
 result={'viewport_checks':checks,'interactions':interactions,'page_errors':errors,'summary':{'viewport_pass':sum(x['loaded'] and not x['horizontal_overflow'] for x in checks),'viewport_total':len(checks),'interaction_pass':sum(x['pass'] for x in interactions),'interaction_total':len(interactions)}}
 Path('verification.json').write_text(json.dumps(result,indent=2));print(json.dumps(result['summary']),flush=True); print('failures', [x for x in interactions if not x['pass']],flush=True); print('JS errors',errors,flush=True)
