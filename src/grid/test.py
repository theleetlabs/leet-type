from pathlib import Path
import os,sys,subprocess
from fontTools.ttLib import TTFont
import uharfbuzz as hb
from shapely import Polygon
os.chdir(Path(__file__).parent)
base='LeetGrid-2.2-RC1'
paths=[base+'.ttf',base+'.woff2']
for p in paths:subprocess.run([sys.executable,'-m','ots',p],check=True)
f,w=map(TTFont,paths)
assert f.getBestCmap()==w.getBestCmap() and set(f.getBestCmap())==set(range(32,127))
assert len(set(f.getBestCmap().values()))==95
assert f['hmtx'].metrics==w['hmtx'].metrics
assert f.getTableData('GPOS')==w.getTableData('GPOS')
for n in f.getGlyphOrder():
 coords=f['glyf'][n].getCoordinates(f['glyf'])
 assert coords==w['glyf'][n].getCoordinates(w['glyf'])
 xy,ends,_=coords
 for a,b in zip([-1]+list(ends),ends):
  ring=xy[a+1:b+1]
  assert Polygon(ring).is_valid and len(set(ring))==len(ring),n
  assert all(0<=x<=f['hmtx'][n][0] and -168<=y<=600 for x,y in ring),n
font=hb.Font(hb.Face(Path(paths[0]).read_bytes()))
def shape(text,kern):
 b=hb.Buffer();b.add_str(text);b.guess_segment_properties();hb.shape(font,b,{'kern':kern})
 assert len(b.glyph_infos)==len(text) and all(i.codepoint for i in b.glyph_infos)
 return sum(p.x_advance for p in b.glyph_positions)
shape(''.join(map(chr,range(32,127))),True)
for word in ['AV','The Leet Labs','theleetlabs','Fresh Race','Black Plate']:
 assert shape(word,True)<shape(word,False)
print('95 characters, outlines, bounds, metrics and shaping passed')
ofl=Path('OFL.txt').read_text().strip()
for face in (f,w,TTFont('baseline.woff2')):
 names=face['name']
 assert names.getDebugName(0)=='Copyright (c) 2026 Aditya Arakeri, with Reserved Font Name "Leet Grid".'
 assert names.getDebugName(9)=='Aditya Arakeri'
 assert names.getDebugName(13)==ofl
 assert names.getDebugName(14)=='https://openfontlicense.org'
print('OFL 1.1 metadata passed')
