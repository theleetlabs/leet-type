from playwright.sync_api import sync_playwright
from pathlib import Path
with sync_playwright() as pw:
 b=pw.chromium.launch(executable_path=__import__('os').environ.get('CHROMIUM'))
 p=b.new_page(viewport={'width':860,'height':960})
 p.goto(Path('LeetGrid-2.2-RC1.html').resolve().as_uri())
 assert p.evaluate("async()=>{await document.fonts.ready;return [...document.fonts].map(f=>f.status)}")==['loaded','loaded']

 for width in [390,1024]:
  p.set_viewport_size({'width':width,'height':900})
  for i in range(4):
   p.locator('#names button').nth(i).click()
   for n in [16,24,32,64]:
    p.fill('#scale',str(n))
    p.click('#theme')
    assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
  p.click('#kern')
  p.locator('#modes button').nth(1).click()
  assert p.locator('article').first.inner_text().startswith('0OO')
 for a in p.locator('a').all():
  with p.expect_download() as d:a.click()
  assert d.value.path().read_bytes()==Path(d.value.suggested_filename).read_bytes()
 b.close()
