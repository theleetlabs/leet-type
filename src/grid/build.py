"""Leet Grid 2.2 RC1. Design coordinates from x-height down."""
from fontTools.fontBuilder import FontBuilder
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.ttLib import TTFont
from fontTools.agl import UV2AGL
from pathlib import Path
import os
os.chdir(Path(__file__).parent)
# Separate counters with a slash. Baseline 50, ascender -20.
forms="""
A 0 -10 10 -20 40 -20 50 -10 50 50 39 50 39 24 11 24 11 50 0 50 / 11 14 39 14 39 -5 34 -10 16 -10 11 -5
B 0 -20 39 -20 49 -10 49 8 42 15 50 23 50 40 40 50 0 50 / 11 -10 34 -10 38 -6 38 5 33 10 11 10 / 11 20 34 20 39 25 39 36 35 40 11 40
C 10 -20 48 -20 48 -10 16 -10 11 -5 11 35 16 40 48 40 48 50 10 50 0 40 0 -10
D 0 -20 36 -20 51 -5 51 35 36 50 0 50 / 11 -10 31 -10 40 -1 40 31 31 40 11 40
E 0 -20 47 -20 42 -10 11 -10 11 9 40 9 40 19 11 19 11 40 47 40 42 50 0 50
F 0 -20 46 -20 41 -10 11 -10 11 10 39 10 39 20 11 20 11 50 0 50
G 10 -20 49 -20 49 -10 16 -10 11 -5 11 35 16 40 39 40 39 22 26 22 26 12 50 12 50 50 10 50 0 40 0 -10
H 0 -20 11 -20 11 10 39 10 39 -20 50 -20 50 50 39 50 39 20 11 20 11 50 0 50
I 0 -20 32 -20 32 -10 21 -10 21 40 32 40 32 50 0 50 0 40 11 40 11 -10 0 -10
J 0 -20 42 -20 42 40 32 50 0 50 0 40 26 40 31 35 31 -10 0 -10
K 0 -20 11 -20 11 10 17 10 38 -20 51 -20 26 15 52 50 38 50 17 20 11 20 11 50 0 50
L 0 -20 11 -20 11 35 16 40 45 40 45 50 10 50 0 40
M 0 -20 12 -20 30 14 48 -20 60 -20 60 50 49 50 49 0 34 29 26 29 11 0 11 50 0 50
N 0 -20 11 -20 41 29 41 -20 52 -20 52 50 41 50 11 1 11 50 0 50
O 10 -20 42 -20 52 -10 52 40 42 50 10 50 0 40 0 -10 / 16 -10 36 -10 41 -5 41 35 36 40 16 40 11 35 11 -5
P 0 -20 39 -20 49 -10 49 14 39 24 11 24 11 50 0 50 / 11 -10 33 -10 38 -5 38 9 33 14 11 14
Q 10 -20 42 -20 52 -10 52 40 49 43 58 54 45 54 42 50 10 50 0 40 0 -10 / 16 -10 36 -10 41 -5 41 33 35 26 23 26 34 40 16 40 11 35 11 -5
R 0 -20 39 -20 49 -10 49 12 39 22 35 22 53 50 40 50 22 22 11 22 11 50 0 50 / 11 -10 33 -10 38 -5 38 7 33 12 11 12
S 10 -20 48 -20 43 -10 16 -10 11 -5 11 5 16 10 39 10 49 20 49 40 39 50 0 50 0 40 33 40 38 35 38 25 33 20 10 20 0 10 0 -10
T 0 -20 52 -20 47 -10 31 -10 31 50 20 50 20 -10 0 -10
U 0 -20 11 -20 11 35 16 40 35 40 40 35 40 -20 51 -20 51 40 41 50 10 50 0 40
V 0 -20 12 -20 26 33 40 -20 52 -20 32 50 20 50
W 0 -20 11 -20 19 30 29 -6 38 -6 48 30 56 -20 67 -20 55 50 43 50 33 14 24 50 12 50
X 0 -20 13 -20 26 5 39 -20 52 -20 32 15 52 50 39 50 26 25 13 50 0 50 20 15
Y 0 -20 12 -20 26 10 40 -20 52 -20 31 22 31 50 20 50 20 22
Z 0 -20 48 -20 48 -10 14 40 48 40 48 50 0 50 0 40 34 -10 0 -10

a 2 0 35 0 44 9 44 50 8 50 0 42 0 20 34 20 34 12 31 9 2 9 / 10 29 34 29 34 41 13 41 10 38
b 0 -20 10 -20 10 0 35 0 44 9 44 41 35 50 0 50 / 10 10 30 10 34 14 34 36 30 40 10 40
c 9 0 41 0 41 10 14 10 10 14 10 36 14 40 41 40 41 50 9 50 0 41 0 9
d 9 0 34 0 34 -20 44 -20 44 50 9 50 0 41 0 9 / 14 10 34 10 34 40 14 40 10 36 10 14
e 9 0 35 0 44 9 44 29 10 29 10 36 15 41 43 41 38 50 9 50 0 41 0 9 / 10 20 34 20 34 13 30 9 14 9 10 13
f 8 -11 17 -20 38 -20 38 -10 22 -10 18 -6 18 0 35 0 35 10 18 10 18 50 8 50 8 10 0 10 0 0 8 0
g 9 0 44 0 44 61 35 70 3 70 3 60 30 60 34 56 34 50 9 50 0 41 0 9 / 14 10 34 10 34 40 14 40 10 36 10 14
h 0 -20 10 -20 10 0 35 0 44 9 44 50 34 50 34 14 30 10 10 10 10 50 0 50
i 0 0 10 0 10 50 0 50 | 0 -20 10 -20 10 -10 0 -10
j 13 0 23 0 23 61 14 70 0 70 0 60 9 60 13 56 | 13 -20 23 -20 23 -10 13 -10
k 0 -20 10 -20 10 20 16 20 32 0 44 0 24 25 45 50 32 50 16 30 10 30 10 50 0 50
l 0 -20 10 -20 10 36 14 40 24 40 24 50 9 50 0 41
m 0 0 57 0 66 9 66 50 56 50 56 14 52 10 38 10 38 50 28 50 28 10 10 10 10 50 0 50
n 0 0 35 0 44 9 44 50 34 50 34 14 30 10 10 10 10 50 0 50
o 9 0 35 0 44 9 44 41 35 50 9 50 0 41 0 9 / 14 10 30 10 34 14 34 36 30 40 14 40 10 36 10 14
p 0 0 35 0 44 9 44 41 35 50 10 50 10 70 0 70 / 10 10 30 10 34 14 34 36 30 40 10 40
q 9 0 44 0 44 70 34 70 34 50 9 50 0 41 0 9 / 14 10 34 10 34 40 14 40 10 36 10 14
r 0 0 31 0 31 10 14 10 10 14 10 50 0 50
s 8 0 41 0 41 9 13 9 10 12 10 20 34 20 42 28 42 42 34 50 0 50 0 41 29 41 32 38 32 30 8 30 0 22 0 8
t 8 -16 18 -16 18 0 38 0 33 10 18 10 18 36 22 40 36 40 36 50 17 50 8 41 8 10 0 10 0 0 8 0
u 0 0 10 0 10 36 14 40 34 40 34 0 44 0 44 50 9 50 0 41
v 0 0 11 0 22 38 33 0 44 0 28 50 16 50
w 0 0 10 0 10 36 14 40 28 40 28 0 38 0 38 40 56 40 56 0 66 0 66 50 9 50 0 41
x 0 0 12 0 22 16 32 0 44 0 28 25 44 50 32 50 22 34 12 50 0 50 16 25
y 0 0 10 0 10 36 14 40 34 40 34 0 44 0 44 61 35 70 3 70 3 60 30 60 34 56 34 50 9 50 0 41
z 0 0 42 0 42 9 14 40 42 40 42 50 0 50 0 41 28 10 0 10
"""
from shapely.geometry import Polygon,box,LineString
from shapely.ops import unary_union as merge
from shapely.affinity import scale,translate
from shapely.geometry.polygon import orient
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
from string import ascii_uppercase
from math import isclose

def chamfer(pts):
    result=list(pts)
    for i,(x,y) in enumerate(pts):
        j=(i+1)%len(pts)
        a,b=pts[j]
        dx,dy=a-x,b-y
        if abs(dx)!=abs(dy) or not 3<=abs(dx)<=10: continue
        prev,nxt=pts[i-1],pts[(j+1)%len(pts)]
        if prev[1]==y and nxt[0]==a:
            result[i]=(x+.32*dx,y);result[j]=(a,b-.32*dy)
        elif prev[0]==x and nxt[1]==b:
            result[i]=(x,y+.32*dy);result[j]=(a-.32*dx,b)
    return result
def outline(text):
    sections=[]
    for part in text.split('|'):
        rings=[]
        for ring in part.split('/'):
            data=iter(map(float,ring.split()))
            rings.append(chamfer(list(zip(data,data))))
        sections.append(Polygon(rings[0],rings[1:]))
    return merge(sections)
G={r[0]:outline(r[1:]) for r in forms.splitlines() if r}
# Open the lower aperture and shorten the e terminal.
G['e']=outline('9 0 35 0 44 9 44 28 10 28 10 36 15 41 42 41 37 50 9 50 0 41 0 9 / 10 19 34 19 34 13 30 9 14 9 10 13')
G['l']=outline('0 -20 10 -20 10 36 14 40 22 40 22 50 9 50 0 41')
G['r']=outline('0 0 30 0 30 10 14 10 10 14 10 50 0 50')
for c,g in G.items():
    assert g.is_valid,c
    # Thin horizontal strokes a little more than stems, retaining extrema.
    x,y,X,Y=g.bounds
    h=scale(scale(g,2,1,origin=(0,0)).buffer(-.49,join_style=2),.5,1,origin=(0,0))
    a,b,A,B=h.bounds
    if c in ascii_uppercase:y=-18
    G[c]=translate(scale(translate(h,-a,-b),(X-x)/(A-a),(Y-y)/(B-b),origin=(0,0)),x,y)
def stroke(*values,w=9):
    p=iter(values)
    return LineString(list(zip(p,p))).buffer(w/2,cap_style=2,join_style=2)
def dot(x,y):return box(x,y,x+10,y+10)
def flip(g):return scale(g,-1,1)
def turn(g):return scale(g,-1,-1)
G['0']=merge([outline('10 -18 34 -18 44 -8 44 40 34 50 10 50 0 40 0 -8 / 14 -9 30 -9 34 -5 34 37 30 41 14 41 10 37 10 -5'),stroke(6,39,38,-7,w=6)])
G['1']=outline('3 -7 19 -18 27 -18 27 41 43 41 43 50 1 50 1 41 17 41 17 -6 3 4')
G['2']=outline('0 -18 35 -18 44 -9 44 10 35 19 10 29 10 41 44 41 44 50 0 50 0 27 7 20 34 9 34 -5 30 -9 0 -9')
G['3']=outline('0 -18 35 -18 44 -9 44 8 36 15 44 23 44 41 35 50 0 50 0 41 30 41 34 37 34 26 28 20 10 20 10 11 28 11 34 5 34 -5 30 -9 0 -9')
G['4']=outline('24 -18 38 -18 38 23 46 23 46 32 38 32 38 50 28 50 28 32 0 32 0 23 / 11 23 28 23 28 -6')
G['5']=outline('0 -18 43 -18 43 -9 10 -9 10 9 35 9 44 18 44 41 35 50 0 50 0 41 30 41 34 37 34 22 30 18 0 18')
G['6']=outline('9 -18 42 -18 42 -9 14 -9 10 -5 10 8 35 8 44 17 44 41 35 50 9 50 0 41 0 -9 / 10 17 30 17 34 21 34 37 30 41 14 41 10 37')
G['7']=outline('0 -18 45 -18 45 -9 21 50 10 50 34 -9 0 -9')
G['8']=outline('9 -18 35 -18 44 -9 44 9 37 15 45 23 45 41 36 50 8 50 -1 41 -1 23 7 15 0 9 0 -9 / 14 -9 30 -9 34 -5 34 6 29 11 15 11 10 6 10 -5 / 15 20 29 20 35 26 35 37 31 41 13 41 9 37 9 26')
G['9']=turn(G['6'])
G.update({'.':dot(0,40),',':outline('0 40 11 40 11 49 4 61 0 61 3 50 0 50'),':':merge([dot(0,4),dot(0,40)]),'!':merge([box(0,-18,10,29),dot(0,40)]),'?':outline('0 -18 33 -18 42 -9 42 8 22 22 22 30 12 30 12 17 32 3 32 -5 28 -9 0 -9 | 12 40 22 40 22 50 12 50'),
'-':box(0,20,30,28),'_':box(0,54,45,62),'+':merge([box(0,16,40,24),box(16,0,24,40)]),'=':merge([box(0,9,40,17),box(0,25,40,33)]),'/':stroke(0,55,30,-20,w=8),'|':box(0,-20,8,60),'[':outline('0 -20 22 -20 22 -12 9 -12 9 52 22 52 22 60 0 60'),'(':stroke(17,-18,5,-6,5,47,17,59),'<':stroke(31,0,4,20,31,40,w=8),'{':stroke(28,-16,13,-16,13,11,4,20,13,29,13,56,28,56,w=8),"'":box(0,-18,8,2),chr(96):stroke(0,-20,11,-7,w=7),'^':stroke(0,6,17,-14,34,6,w=8),'~':stroke(0,25,9,16,29,24,38,15,w=8)})
G[';']=merge([G[','],dot(0,4)])
for a,b in zip('([<{/',')]>}'+chr(92)):G[b]=flip(G[a])
G['"']=merge([G["'"],box(16,-18,24,2)])
G['#']=merge([stroke(i,49,i+7,-13,w=7) for i in [7,26]]+[box(0,i,40,i+7) for i in [4,26]])
G['*']=merge([stroke(16,-14,16,22,w=7),stroke(0,-5,32,13,w=7),stroke(0,13,32,-5,w=7)])
G['$']=merge([G['S'],box(20,-24,28,56)])
G['%']=merge([box(0,-17,19,8).difference(box(6,-11,13,2)),box(29,24,48,49).difference(box(35,30,42,43)),stroke(4,49,44,-17,w=7)])
G['@']=merge([stroke(49,48,12,48,4,40,4,-6,12,-14,54,-14,62,-6,62,29,41,29,41,4,20,4,20,29,41,29,w=8)])
G['&']=merge([stroke(52,48,8,4,8,-8,14,-14,32,-14,38,-8,38,2,5,28,5,39,12,46,29,46,50,21,w=8)])
assert set(G)==set(map(chr,range(33,127)))
cm={i:UV2AGL.get(i,'uni%04X'%i) for i in range(32,127)}
gs={};mt={}
for c,g in [('',box(0,-18,42,50).difference(box(8,-10,34,42))),(' ',None),*sorted(G.items())]:
 name=cm[ord(c)] if c else '.notdef'
 pen=TTGlyphPen(None);w=200;left=0
 if g:
  assert g.is_valid,c
  if c.isdigit():left=round((456-8*(g.bounds[2]-g.bounds[0]))/2);w=456
  else:left=40;w=round((g.bounds[2]-g.bounds[0])*8)+80
  for part in getattr(g,'geoms',[g]):
   part=orient(part,1)
   for ring in [part.exterior,*part.interiors]:
    pts=[(round(8*(x-g.bounds[0]))+left,round(8*(50-y))) for x,y in list(ring.coords)[:-1]]
    assert Polygon(pts).is_valid,c
    pen.moveTo(pts[0])
    for p in pts[1:]:pen.lineTo(p)
    pen.closePath()
 gs[name]=pen.glyph();mt[name]=(w,left)
family='Leet Grid 2.2 RC1';base='LeetGrid-2.2-RC1'
f=FontBuilder(640,isTTF=True);f.setupGlyphOrder(list(gs));f.setupCharacterMap(cm);f.setupGlyf(gs)
f.setupHorizontalMetrics(mt);f.setupHorizontalHeader(ascent=600,descent=-168)
ofl_text=Path("OFL.txt").read_text().strip()
f.setupNameTable(dict(
    copyright=ofl_text.splitlines()[0],
    familyName=family,
    styleName='Regular',
    uniqueFontIdentifier='The Leet Labs '+family,
    fullName=family+' Regular',
    version='Version 2.200; RC1',
    psName='LeetGrid22RC1-Regular',
    manufacturer='The Leet Labs',
    designer='Aditya Arakeri',
    description='A geometric display font from The Leet Labs for wordmarks, hardware labels and short headings.',
    # Optional: add vendorURL and designerURL once your company site and public repo URL are finalized.
    licenseDescription=ofl_text,
    licenseInfoURL="https://openfontlicense.org",
))
f.setupOS2(sTypoAscender=600,sTypoDescender=-168,sTypoLineGap=0,usWinAscent=600,usWinDescent=168,sxHeight=400,sCapHeight=544,fsType=0)
f.setupPost();f.setupMaxp();f.font['head'].fontRevision=2.2
pairs={}
for adj,group in [(-4,'he el le ee la ab bs ai id ra me Bl an nk Sl te'),(-8,'th et tl Ra Fr am kS Th Le La rt tr tt Ta ri'),(4,'dF rn cl vv'),(-24,'AV VA AW WA TA AT LT LV LY YA AY'),(-16,'To Te Ty Yo Ya Ye Vo Va Wo Wa Fo FA PA'),(-12,'LT Lo Tr RV Tw Tu Ly Ve Vy We')]:
 for pair in group.split():pairs[pair]=adj
addOpenTypeFeaturesFromString(f.font,'languagesystem DFLT dflt; languagesystem latn dflt; feature kern {'+''.join(f'pos {a} {b} {k};' for (a,b),k in pairs.items())+'} kern;')
f.font.recalcTimestamp=False;f.font['head'].created=f.font['head'].modified=3880569600
f.save(base+'.ttf');f.font.flavor='woff2';f.save(base+'.woff2')
from base64 import b64encode
from html import escape
html=Path('tester.html.in').read_text().replace('@LICENSE@',escape(ofl_text))
for tag,file in [('OLD','baseline.woff2'),('WEB',base+'.woff2'),('TTF',base+'.ttf')]:
 html=html.replace('@'+tag+'@','data:font/'+file.split('.')[-1]+';base64,'+b64encode(Path(file).read_bytes()).decode())
Path(base+'.html').write_text(html)

from hashlib import sha256
dist_files=['OFL.txt','LICENSE',base+'.ttf',base+'.woff2',base+'.html','baseline.woff2','leet-grid.css']
Path('SHA256SUMS').write_text(''.join(sha256(Path(n).read_bytes()).hexdigest()+'  '+n+chr(10) for n in dist_files))
