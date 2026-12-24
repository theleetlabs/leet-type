"""Write the release zips to dist: one per font, plus LeetType with all of them."""
from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED,ZipInfo
import base64,hashlib,json
root=Path(__file__).resolve().parent
dist=root/'dist'
dist.mkdir(exist_ok=True)
RELEASE='0.6' # Name of the all-fonts zip and the GitHub release. Each font keeps its own version.
DATE=(2026,12,24,0,0,0)
families={
 'Mono':('0.6',[('Thin',100),('Regular',400),('Bold',700)],'Editors and terminals','ui-monospace, monospace'),
 'Sans':('0.4',[('Regular',400)],'Interface text','system-ui, sans-serif'),
 'Grid':('2.2-RC1',[('2.2-RC1',400)],'Titles and wordmarks','system-ui, sans-serif')}
html=(root/f'tester/Leet-Type-{RELEASE}.html').read_bytes()
cov=json.loads((root/'tester/coverage.json').read_text())
for single in [None,*families]:
 name='Leet'+single+'-'+families[single][0] if single else 'LeetType-'+RELEASE
 ofl=root/'LICENSE' if not single else root/'src'/single.lower()/'OFL.txt'
 items={'OFL.txt':ofl.read_bytes(),'LICENSE':(root/'MIT.txt').read_bytes()}
 weights='Thin 100, Regular 400 and Bold 700' if single=='Mono' else 'Regular 400' if single else 'Mono in three weights, Sans and Grid in Regular'
 info=['# '+name,weights+' · SIL OFL 1.1 · The Leet Labs','Open the TTF files in Desktop to install. Disable older versions of the same family first. For web use copy Web intact and link Web/fonts.css. Keep OFL.txt with the fonts. LICENSE (MIT) covers the stylesheet.']
 if not single:
  items['Preview.html']=html
  info.append('Open Preview.html locally to try all three without installation. Use the language samples to check fallback.')
 items['FALLBACKS.md']=(root/'FALLBACKS.md').read_bytes()
 items['coverage.json']=json.dumps({k:v for k,v in cov.items() if not single or k==single}).encode()
 css=''
 for fam,(ver,cuts,role,fallback) in families.items():
  if single and single!=fam:continue
  for cut,weight in cuts:
   stem='Leet'+fam+'-'+cut
   for ext,folder in [('ttf','Desktop'),('woff2','Web')]:
    filename=stem+'.'+ext
    data=(root/'src'/fam.lower()/filename).read_bytes()
    assert base64.b64encode(data) in html,filename+' is not in the tester. Run tester/build.py.'
    items[folder+'/'+filename]=data
   css+=f'@font-face {{font-family:"Leet {fam}";src:url("./{stem}.woff2") format("woff2");font-weight:{weight};font-style:normal;font-display:swap}}\n'
  css+=f'.leet-{fam.lower()} {{font-family:"Leet {fam}", {fallback};font-weight:400}}\n'
  info.append(f'## Leet {fam} {ver}\n\n{role}. CSS class .leet-{fam.lower()}.'+(' Desktop family name is Leet Grid 2.2 RC1.' if fam=='Grid' else ''))
 info.append(('It supports' if single else 'All three support')+' printable ASCII. Language coverage is limited. Test fallback and spacing in your target app before deployment.')
 items['README.md']='\n\n'.join(info).encode()
 for key in families:
  if single and key!=single:continue
  fallback='ui-monospace,monospace' if key=='Mono' else 'system-ui,sans-serif'
  css+='.leet-'+key.lower()+':is(:lang(ar),:lang(he),:lang(hi),:lang(kn),:lang(ja),:lang(zh),:lang(ko),:lang(ru),:lang(el),:lang(vi)){font-family:'+fallback+'}\n'
 items['Web/fonts.css']=css.encode()
 items['SHA256SUMS']=''.join(hashlib.sha256(data).hexdigest()+'  '+path+'\n' for path,data in items.items()).encode()
 dest=dist/(name+'.zip')
 with ZipFile(dest,'w') as z:
  for path,data in items.items():z.writestr(ZipInfo(name+'/'+path,DATE),data,compress_type=ZIP_DEFLATED)
 with ZipFile(dest) as z:
  assert z.testzip() is None
  for path,data in items.items():assert z.read(name+'/'+path)==data
 print(dest.name,dest.stat().st_size)
