import unicodedata as U
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.cu2quPen import Cu2QuPen
from fontTools.svgLib.path import parse_path
import pathops as po

def extend(cm,gs,mt,accents):
 def put(c,pen,adv=600):
  n='uni%04X'%ord(c);cm[ord(c)]=n;g=gs[n]=pen.glyph()
  mt[n]=(adv,min((x for x,y in getattr(g,'coordinates',[])),default=0))
 def copy(pen,c,x,y,w,h):
  g=gs[cm[ord(c)]];xy=g.coordinates
  a,b=min(t[0] for t in xy),min(t[1] for t in xy)
  u,v=w/(max(t[0] for t in xy)-a),h/(max(t[1] for t in xy)-b)
  g.draw(TransformPen(pen,(u,0,0,v,x-u*a,y-v*b)),None)
 for c,l in zip('¹²³ªº','123ao'):
  p=TTGlyphPen(None);copy(p,l,40,346,250,374);put(c,p,330)
 for c,l in zip('©®','CR'):
  p=TTGlyphPen(None);copy(p,'O',20,50,560,625);copy(p,l,191,208,218,308);put(c,p)
 for c,n,d in [('¼','1','4'),('½','1','2'),('¾','3','4')]:
  p=TTGlyphPen(None);copy(p,n,12,409,207,315);copy(p,d,375,0,212,315);copy(p,'/',56,0,486,720);put(c,p)
 put(chr(173),TTGlyphPen(None),0)
 for mark,path in accents.items():
  p=TTGlyphPen(None);s=po.Path();parse_path(path,s.getPen());s.stroke(6,po.LineCap.BUTT_CAP,po.LineJoin.MITER_JOIN,2)
  s=po.simplify(s);s.convertConicsToQuads(.02)
  s.draw(TransformPen(Cu2QuPen(p,.75),(10,0,0,-10,0,720 if mark in '̧̨' else 520)))
  put(mark,p,0)
 features='languagesystem DFLT dflt; languagesystem latn dflt; feature ccmp {'
 for i in range(192,384):
  assert i in cm,chr(i)
  seq=U.normalize('NFD',chr(i))
  if len(seq)==2:features+=f'sub {cm[ord(seq[0])]} {cm[ord(seq[1])]} by {cm[i]};'
 return features+'} ccmp;'
