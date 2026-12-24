import os,pathops as po
from pathlib import Path
from fontTools.fontBuilder import FontBuilder
from fontTools.ttLib import TTFont
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.svgLib.path import parse_path
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString
from fontTools.agl import UV2AGL
os.chdir(Path(__file__).parent)
def make():
 family='Leet Sans'
 base=family.replace(' ','')+'-Regular'
 old=TTFont('reference/'+base+'.woff2')
 cm=old.getBestCmap().copy(); src=old.getGlyphSet()
 glyphs={};metrics={}
 # One line per character: paths.txt has A-Z, a-z and 0-9, extra.txt the rest.
 paths={l[0]:l[2:] for file in ('paths.txt','extra.txt') for l in Path(file).read_text().splitlines() if l}
 for t,c,bar in [('Ð','D','M-9 36H19'),('Đ','D','M-10 36H18'),('đ','d','M23 7H52'),('Ø','O','M0 74L52 -2'),('ø','o','M0 74L41 18'),('Ł','L','M-9 46L23 26'),('ł','l','M-12 47L16 28'),('Ŧ','T','M9 32H41'),('ŧ','t','M-2 43H28'),('Ħ','H','M-8 14H53'),('ħ','h','M-10 7H16'),('Ŀ','L','M28 28V38'),('ŀ','l','M22 28V38')]:paths[t]=paths[c]+' '+bar
 for c in paths:cm[ord(c)]=UV2AGL.get(ord(c),'uni%04X'%ord(c))
 for i,name in [(0,'.notdef')]+sorted(cm.items()):
  c=chr(i);pen=TTGlyphPen(None);lsb=0;advance=270
  if c in paths:
   p=po.Path();parse_path(paths[c],p.getPen())
   thick=8.65 if c.isalnum() else 7.4
   p.stroke(thick,po.LineCap.BUTT_CAP,po.LineJoin.MITER_JOIN,2)
   p=po.simplify(p);p.convertConicsToQuads(.02)
   x,y,X,Y=p.bounds
   sx=9.65
   width=round(sx*(X-x))
   if c.isdigit():
    advance=576;lsb=(advance-width)//2
   else:
    lsb=32 if c in 'AVWTYvwyx' else 74 if c in 'ilI' else 52
    advance=width+2*lsb
   p.draw(TransformPen(Cu2QuPen(pen,0.75),(sx,0,0,-10,lsb-sx*x,720)))
  elif c!=' ':
   g=old['glyf'][name];sx=1.31
   advance=round(src[name].width*sx)
   lsb=(advance-round((g.xMax-g.xMin)*sx))//2
   src[name].draw(TransformPen(pen,(sx,0,0,1.30,lsb-sx*g.xMin,0)))
  glyphs[name]=pen.glyph();metrics[name]=(advance,lsb)
 cm[160]='space'
 import unicodedata
 accents={'́':'M-5 -9L5 -19','̀':'M5 -9L-5 -19','̂':'M-11 -9L0 -18L11 -9','̈':'M-9 -11V-19 M9 -11V-19','̃':'M-13 -11Q-9 -19 0 -14Q9 -9 13 -17','̊':'M0 -7C-9 -7 -9 -20 0 -20S9 -7 0 -7Z','̧':'M1 71L-3 79Q6 78 5 85Q4 91 -6 89'}
 accents.update({'̄':'M-12 -13H12','̆':'M-11 -19Q0 -4 11 -19','̇':'M0 -18V-10','̌':'M-11 -19L0 -10L11 -19','̋':'M-12 -8L-5 -19 M2 -8L9 -19','̨':'M6 70Q-10 91 9 90'})
 for uni in range(192,384):
  char=chr(uni);decomp=unicodedata.normalize('NFD',char)
  if len(decomp)!=2 or decomp[1] not in accents:continue
  letter,mark=decomp
  original=glyphs[letter];adv,left=metrics[letter]
  if letter=="i":adv=320
  pen=TTGlyphPen(None)
  xy,ends,flags=original.getCoordinates(glyphs)
  start=0
  for end in ends:
   segment=xy[start:end+1]
   if letter not in 'ij' or min(y for x,y in segment)<600:
    from fontTools.ttLib.tables._g_l_y_f import Glyph
    from copy import deepcopy
    part=deepcopy(original);part.coordinates=xy[start:end+1];part.flags=flags[start:end+1];part.endPtsOfContours=[end-start];part.numberOfContours=1
    part.draw(TransformPen(pen,(1,0,0,1,(adv-metrics[letter][0])//2,0)),None)
   start=end+1
  side=char in 'ďťľĽ'
  if side:adv+=115
  p=po.Path();parse_path('M4 -19L0 -5' if side else accents[mark],p.getPen())
  p.stroke(5 if mark=='̊' else 6,po.LineCap.BUTT_CAP,po.LineJoin.MITER_JOIN,2)
  p=po.simplify(p);p.convertConicsToQuads(.02)
  p.draw(TransformPen(Cu2QuPen(pen,.75),(min(10,(adv-12)/(p.bounds[2]-p.bounds[0])),0,0,-10,(adv-80 if side else adv*.68 if mark=='̨' else adv/2),720 if letter.isupper() or mark in '̧̨' else 520)))
  name=UV2AGL.get(uni,'uni%04X'%uni);cm[uni]=name;glyphs[name]=pen.glyph()
  metrics[name]=(adv,min(x for x,y in glyphs[name].coordinates))
 from additions import extend
 features=extend(cm,glyphs,metrics,accents)
 f=FontBuilder(1000,isTTF=True);f.setupGlyphOrder(list(glyphs));f.setupCharacterMap(cm);f.setupGlyf(glyphs);f.setupHorizontalMetrics(metrics);f.setupHorizontalHeader(ascent=950,descent=-250)
 lic=Path('OFL.txt').read_text().strip()
 f.setupNameTable(dict(familyName=family,styleName='Regular',fullName=family+' Regular',psName=base,version='Version 0.400',uniqueFontIdentifier=base+' 0.400',copyright=lic.splitlines()[0],licenseDescription=lic,licenseInfoURL='https://openfontlicense.org',manufacturer='The Leet Labs',designer='Aditya Arakeri'))
 f.setupOS2(sTypoAscender=950,sTypoDescender=-250,sTypoLineGap=0,usWinAscent=950,usWinDescent=250,sxHeight=520,sCapHeight=720,fsType=0,fsSelection=64)
 f.setupPost(isFixedPitch=0);f.setupMaxp()
 groups=[(-44,'AV VA AW WA TA AT LT LV LY YA AY To Ta Te Yo Ya Ye'),(-29,'Ty Tu Tr Tw Vo Va Ve Vy Wo Wa We Fo FA PA Lo Ly'),(-14,'Th Le La Ti Fi Ra Fr Bl ke ko vo we ye rt ry rv Vy'),(-8,'he ee et tl lt ai te me la bs el th ab'),(10,'rn cl')]
 pairs={p:k for k,l in groups for p in l.split()}
 features+=' feature kern {'+''.join(f'pos {a} {b} {k};' for (a,b),k in pairs.items())+'} kern;'
 addOpenTypeFeaturesFromString(f.font,features)
 f.font['head'].fontRevision=.4;f.font.recalcTimestamp=False;f.font['head'].created=f.font['head'].modified=3880656000
 f.save(base+'.ttf');f.font.flavor='woff2';f.save(base+'.woff2')
make()
