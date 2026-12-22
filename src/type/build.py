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
def make(m):
 family='Leet Mono' if m else 'Leet Sans'
 base=family.replace(' ','')+'-Regular'
 old=TTFont('reference/'+base+'.woff2')
 cm=old.getBestCmap().copy(); src=old.getGlyphSet()
 glyphs={};metrics={}
 paths={l[0]:l[2:] for l in Path('paths.txt').read_text().splitlines() if l}
 paths.update({'(':'M19 -5Q3 15 3 40Q3 65 19 85',')':'M0 -5Q16 15 16 40Q16 65 0 85','?':'M0 14C9 -4 39 1 39 18C39 35 17 35 17 51 M17 62V72','!':'M0 0V51 M0 62V72','…':'M0 62V72 M18 62V72 M36 62V72','–':'M0 42H42','—':'M0 42H80','−':'M0 36H42','‘':'M0 0L6 16','’':'M6 0L0 16','“':'M0 0L6 16 M16 0L22 16','”':'M6 0L0 16 M22 0L16 16','→':'M0 36H48 M30 16L50 36L30 56','←':'M50 36H2 M20 16L0 36L20 56','↑':'M20 66V7 M0 26L20 6L40 26','↓':'M20 6V65 M0 46L20 66L40 46'})
 if m:
  paths.update(i='M-14 24H2V68 M-15 68H19 M2 0V10',l='M-14 1H0V54Q0 73 20 67',r='M-10 24H2V72 M2 45Q4 20 28 25',j='M-13 24H5V75Q5 91 -16 90 M5 0V10',f='M-15 68H20 M0 68V18Q0 -4 22 3 M-14 27H20')
  paths['0']+=' M20 29V43'
  paths['a']='M40 20V72 M0 46C0 15 40 14 40 46S0 77 0 46Z'
  paths['t']='M10 5V58L20 68H35 M-4 25H34'
  paths['m']='M0 20V72 M0 41C0 19 21 15 21 40V72 M21 41C21 19 42 15 42 40V72'
 else:paths['I']='M0 4H23 M11.5 4V68 M0 68H23'
 paths.update({l[0]:l[2:] for l in Path('extra.txt').read_text().splitlines()})
 for t,c,bar in [('Ð','D','M-9 36H19'),('Đ','D','M-10 36H18'),('đ','d','M23 7H52'),('Ø','O','M0 74L52 -2'),('ø','o','M0 74L41 18'),('Ł','L','M-9 46L23 26'),('ł','l','M-12 47L16 28'),('Ŧ','T','M9 32H41'),('ŧ','t','M-2 43H28'),('Ħ','H','M-8 14H53'),('ħ','h','M-10 7H16'),('Ŀ','L','M28 28V38'),('ŀ','l','M22 28V38')]:paths[t]=paths[c]+' '+bar
 if m:paths['ı']=paths['i'].split(' M2 0')[0]
 for c in paths:cm[ord(c)]=UV2AGL.get(ord(c),'uni%04X'%ord(c))
 for i,name in [(0,'.notdef')]+sorted(cm.items()):
  c=chr(i);pen=TTGlyphPen(None);lsb=0;advance=600 if m else 270
  if c in paths:
   p=po.Path();parse_path(paths[c],p.getPen())
   thick=(7.9 if m else 8.65) if c.isalnum() else 7.4
   if c in 'mwMW' and m:thick=7.25
   p.stroke(thick,po.LineCap.BUTT_CAP,po.LineJoin.MITER_JOIN,2)
   p=po.simplify(p);p.convertConicsToQuads(.02)
   x,y,X,Y=p.bounds
   sx=min(10,(508 if c in 'mwMW' else 488)/(X-x)) if m else 9.65
   if m and c in '0Oo':sx=9.4
   width=round(sx*(X-x))
   if m or c.isdigit():
    advance=600 if m else 576;lsb=(advance-width)//2
   else:
    lsb=32 if c in 'AVWTYvwyx' else 74 if c in 'ilI' else 52
    advance=width+2*lsb
   p.draw(TransformPen(Cu2QuPen(pen,0.75),(sx,0,0,-10,lsb-sx*x,720)))
  elif c!=' ':
   g=old['glyf'][name];box=i>=0x2500
   sx=1.5 if m else 1.31
   if m and not box:sx=min(sx,510/(g.xMax-g.xMin))
   if not m:advance=round(src[name].width*sx)
   lsb=round(g.xMin*sx) if box else (advance-round((g.xMax-g.xMin)*sx))//2
   src[name].draw(TransformPen(pen,(sx,0,0,1.5625 if box else 1.30,lsb-sx*g.xMin,0)))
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
  if letter=="i" and not m:adv=320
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
  if side and not m:adv+=115
  p=po.Path();parse_path('M4 -19L0 -5' if side else accents[mark],p.getPen())
  p.stroke(5 if mark=='̊' else 6,po.LineCap.BUTT_CAP,po.LineJoin.MITER_JOIN,2)
  p=po.simplify(p);p.convertConicsToQuads(.02)
  p.draw(TransformPen(Cu2QuPen(pen,.75),(min(10,(adv-12)/(p.bounds[2]-p.bounds[0])),0,0,-10,(adv-80 if side else adv*.68 if mark=='̨' else adv/2),720 if letter.isupper() or mark in '̧̨' else 520)))
  name=UV2AGL.get(uni,'uni%04X'%uni);cm[uni]=name;glyphs[name]=pen.glyph()
  metrics[name]=(adv,min(x for x,y in glyphs[name].coordinates))
 from additions import extend
 features=extend(cm,glyphs,metrics,m,accents)
 f=FontBuilder(1000,isTTF=True);f.setupGlyphOrder(list(glyphs));f.setupCharacterMap(cm);f.setupGlyf(glyphs);f.setupHorizontalMetrics(metrics);f.setupHorizontalHeader(ascent=950,descent=-250)
 lic=Path('OFL.txt').read_text().strip()
 f.setupNameTable(dict(familyName=family,styleName='Regular',fullName=family+' Regular',psName=base,version='Version 0.400',uniqueFontIdentifier=base+' 0.400',copyright=lic.splitlines()[0],licenseDescription=lic,licenseInfoURL='https://openfontlicense.org',manufacturer='The Leet Labs',designer='Aditya Arakeri'))
 f.setupOS2(sTypoAscender=950,sTypoDescender=-250,sTypoLineGap=0,usWinAscent=950,usWinDescent=250,sxHeight=520,sCapHeight=720,fsType=0,fsSelection=64)
 f.setupPost(isFixedPitch=int(m));f.setupMaxp()
 if not m:
  groups=[(-44,'AV VA AW WA TA AT LT LV LY YA AY To Ta Te Yo Ya Ye'),(-29,'Ty Tu Tr Tw Vo Va Ve Vy Wo Wa We Fo FA PA Lo Ly'),(-14,'Th Le La Ti Fi Ra Fr Bl ke ko vo we ye rt ry rv Vy'),(-8,'he ee et tl lt ai te me la bs el th ab'),(10,'rn cl')]
  pairs={p:k for k,l in groups for p in l.split()}
  features+=' feature kern {'+''.join(f'pos {a} {b} {k};' for (a,b),k in pairs.items())+'} kern;'
 addOpenTypeFeaturesFromString(f.font,features)
 f.font['head'].fontRevision=.4;f.font.recalcTimestamp=False;f.font['head'].created=f.font['head'].modified=3880656000
 f.save(base+'.ttf');f.font.flavor='woff2';f.save(base+'.woff2')
make(True);make(False)
from base64 import b64encode
import json
styles=rows=css=''
coverage={}
for name in ['Mono','Sans','Grid']:
 file='Leet'+name+('-Regular' if name!='Grid' else '-2.2-RC1')
 coverage[name]=sorted(TTFont(file+'.ttf').getBestCmap())
 links=''
 for ext in ['woff2','ttf']:
  path=file+'.'+ext
  uri='data:font/'+ext+';base64,'+b64encode(Path(path).read_bytes()).decode()
  links+=f'<a href="{uri}" download="{path}">{ext.upper()}</a>'
  if ext=='woff2':
   styles+=f'@font-face{{font-family:{name};src:url({uri})}}'
   css+=f'@font-face{{font-family:"Leet {name}";src:url("{path}") format("woff2");font-weight:400;font-display:swap}}\n'
 rows+=f'<section><small>LEET {name.upper()} / {len(coverage[name])}</small><div>{links}</div><article dir="auto" class="{name}"></article><span></span></section>'
Path('coverage.json').write_text(json.dumps(coverage))
Path('leet-type.css').write_text(css)
Path('Leet-Type-0.4.html').write_text(Path('template.html').read_text().replace('@FONTS@',styles).replace('@ROWS@',rows).replace('@COV@',json.dumps(coverage)))
