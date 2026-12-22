from fontTools.ttLib import TTFont
from pathlib import Path; import os; os.chdir(Path(__file__).resolve().parent)
from pathlib import Path
import subprocess,sys,uharfbuzz as hb
for fam in ('Mono','Sans'):
 base='Leet'+fam+'-Regular.'
 for ext in ('woff2','ttf'):subprocess.run([sys.executable,'-m','ots',base+ext],check=True)
 f,w=[TTFont(base+ext) for ext in ('ttf','woff2')]
 assert f.getBestCmap()==w.getBestCmap() and set(range(32,127))<=set(f.getBestCmap())
 assert f['hmtx'].metrics==w['hmtx'].metrics
 for n in f.getGlyphOrder():assert f['glyf'][n].getCoordinates(f['glyf'])==w['glyf'][n].getCoordinates(w['glyf'])
 font=hb.Font(hb.Face(Path(base+'ttf').read_bytes()))
 b=hb.Buffer();b.add_str(''.join(map(chr,sorted(f.getBestCmap()))));b.guess_segment_properties();hb.shape(font,b)
 assert all(i.codepoint for i in b.glyph_infos)
 if fam=='Mono':
  assert {p.x_advance for p in b.glyph_positions}<={600,0}
  for code in [9472,9474]:
   g=f['glyf'][f.getBestCmap()[code]]
   assert (g.xMin,g.xMax)==(0,600) if code==9472 else (g.yMin,g.yMax)==(-250,950)
 else:assert 'GPOS' in f
 print(fam,len(b.glyph_infos))
 for n in f.getGlyphOrder():
  g=f['glyf'][n]
  if g.numberOfContours and f['hmtx'][n][0]:assert 0<=g.xMin<g.xMax<=f['hmtx'][n][0] and -250<=g.yMin<g.yMax<=950,(n,g.xMin,g.xMax,g.yMin,g.yMax)
 import unicodedata as ud
 cmap=f.getBestCmap()
 assert set(range(160,384))<=set(cmap)
 if fam=='Mono':
  assert set(range(0x2500,0x25a0))<=set(cmap)
  for i,n in cmap.items():assert f['hmtx'][n][0]==(0 if ud.combining(chr(i)) or i==173 else 600)
 def run(text):
  b=hb.Buffer();b.add_str(text);b.guess_segment_properties();hb.shape(font,b)
  return [(g.codepoint,pos.x_advance) for g,pos in zip(b.glyph_infos,b.glyph_positions)]
 for i in range(192,384):
  assert run(chr(i))==run(ud.normalize('NFD',chr(i))),chr(i)
 for text in ['Straße','İstanbul','Łódź','¿Qué tal?','€₹£¥₩','français','Český','Zürich']:
  assert all(i for i,w in run(text))
 assert not run('語')[0][0]

 def outline(ch):
  g=f['glyf'][cmap[ord(ch)]];return list(g.getCoordinates(f['glyf'])[0])
 for left,right in ['‘’','“”']:
  assert outline(left)!=outline(right),'opening and closing quotes must differ'
 for face in (f,w):
  assert face['name'].getDebugName(13)==Path('OFL.txt').read_text().strip()
  assert face['name'].getDebugName(14)=='https://openfontlicense.org'
