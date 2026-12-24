import os
from playwright.sync_api import sync_playwright
from pathlib import Path
os.chdir(Path(__file__).parent)
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=os.getenv('CHROMIUM'))
 p=b.new_page(viewport={'width':940,'height':990})
 p.goto(Path('Leet-Type-0.6.html').resolve().as_uri())
 def ready():p.evaluate('async()=>{await document.fonts.ready}')
 ready()
 # The sample stays local.
 c=p.context.new_cdp_session(p);c.send('DOM.enable');c.send('CSS.enable')
 def fonts():
  ready()
  node=c.send('DOM.querySelector',{'nodeId':c.send('DOM.getDocument')['root']['nodeId'],'selector':'article.Sans'})
  return c.send('CSS.getPlatformFontsForNode',node)['fonts']
 print(fonts());assert all(f['isCustomFont'] for f in fonts())
 p.click('#nfd');assert all(f['isCustomFont'] for f in fonts())
 p.get_by_text('JA',exact=True).click();print(fonts());assert len({f['isCustomFont'] for f in fonts()})==2
 p.click('#whole');assert not any(f['isCustomFont'] for f in fonts())
 p.click('#whole');p.click('#off');assert not any(f['isCustomFont'] for f in fonts())
 p.set_viewport_size({'width':390,'height':840})
 p.click('#theme')
 for a in p.locator('#examples button').all():
  a.click();assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
 for a in p.locator('a').all():
  with p.expect_download() as d:a.click()
  assert next(Path('../src').rglob(d.value.suggested_filename)).read_bytes()==d.value.path().read_bytes()
 p.route('http://localhost/**',lambda r:r.fulfill(status=404) if r.request.url.endswith('woff2') else r.fulfill(content_type='text/html',body='<style>'+Path('leet-type.css').read_text()+'</style><article class=Sans style="font-family:Leet Sans,system-ui">Night Circuit</article>'))
 p.goto('http://localhost/');assert not any(f['isCustomFont'] for f in fonts())
 b.close()
