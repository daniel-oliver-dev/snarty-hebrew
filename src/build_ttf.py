import sys
from fontTools.fontBuilder import FontBuilder
from fontTools.ttLib import TTFont
from fontTools.pens.ttGlyphPen import TTGlyphPen
from fontTools.pens.recordingPen import DecomposingRecordingPen
from shapely.geometry import Polygon
from shapely.geometry.polygon import orient
from shapely import affinity
from shapely.ops import unary_union
import letters
def polys(g): return [g] if g.geom_type=='Polygon' else [p for p in g.geoms if p.geom_type=='Polygon']
def build(name,glyphs,out):       # glyphs: char->(shape,advance)
    order=['.notdef']+['u%04X'%ord(c) for c in glyphs]; gl={'.notdef':TTGlyphPen(None).glyph()}; m={'.notdef':(600,0)}
    for c,(g,adv) in glyphs.items():
        pen=TTGlyphPen(None)
        for p in polys(g):
            p=orient(p,-1)
            for ring in [p.exterior,*p.interiors]:
                pts=[(round(x),round(y)) for x,y in ring.coords][:-1]
                pen.moveTo(pts[0]); [pen.lineTo(q) for q in pts[1:]]; pen.closePath()
        n='u%04X'%ord(c); gl[n]=pen.glyph(); m[n]=(round(adv),round(g.bounds[0]))
    fb=FontBuilder(1000,isTTF=True); fb.setupGlyphOrder(order); fb.setupCharacterMap({ord(c):'u%04X'%ord(c) for c in glyphs})
    fb.setupGlyf(gl); fb.setupHorizontalMetrics(m); fb.setupHorizontalHeader(ascent=980,descent=-300)
    fb.setupNameTable({'familyName':name,'styleName':'Regular'}); fb.setupOS2(sTypoAscender=980,sTypoDescender=-300,usWinAscent=980,usWinDescent=300); fb.setupPost(); fb.save(out)
G=letters.G
build('KHeb A',{c:(g,600) for c,g in G.items()},'A.ttf')
SB=62
build('KHeb B',{c:(affinity.translate(g,SB-g.bounds[0]),g.bounds[2]-g.bounds[0]+2*SB) for c,g in G.items()},'B.ttf')
# C: Noto Sans Hebrew with every curve replaced by a straight facet, scaled to the same height
nf=TTFont('/usr/share/fonts/noto/NotoSansHebrew-Medium.ttf'); gs=nf.getGlyphSet(); cm=nf.getBestCmap(); upm=nf['head'].unitsPerEm
def facet(ch):
    pen=DecomposingRecordingPen(gs); gs[cm[ord(ch)]].draw(pen); rings=[];cur=[]
    for op,a in pen.value:
        if op=='moveTo': cur=[a[0]]
        elif op=='lineTo': cur.append(a[0])
        elif op in('qCurveTo','curveTo'):
            if op=='qCurveTo':
                off=a[:-1]
                for p,q in zip(off,off[1:]): cur.append(((p[0]+q[0])/2,(p[1]+q[1])/2))
            else:
                p0=cur[-1]; cur.append(tuple((p0[i]+3*a[0][i]+3*a[1][i]+a[2][i])/8 for i in(0,1)))
            cur.append(a[-1])
        else: rings.append(cur)
    out=None
    for r in rings:
        p=Polygon(r).buffer(0); out=p if out is None else out.symmetric_difference(p)
    return out.simplify(upm*.014)
hh=facet('ה').bounds[3]; k=600/hh
C={}
for c in G: 
    if ord(c) in cm: C[c]=(affinity.scale(facet(c),k,k,origin=(0,0)),gs[cm[ord(c)]].width*k)
build('KHeb C',C,'C.ttf'); print('C scale',k,'missing',[c for c in G if c not in C])
