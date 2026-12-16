"""Merge each draft's Hebrew into copies of the original fonts; verify nothing else changed."""
import os,freetype,numpy as np
from rbfont import Font
import letters
TEXT=list(letters.G)
for v in 'ABC':
    os.makedirs(f'../build/{v}',exist_ok=True)
    for n in (12,15,22,29):
        name=f'{n}-KodeMono-SemiBold.fnt'; F=Font('../original/'+name); O=Font('../original/'+name)
        f=freetype.Face(v+'.ttf'); f.set_char_size(0,n*64,60,60)
        for c in TEXT:
            f.load_char(c,freetype.FT_LOAD_RENDER|freetype.FT_LOAD_TARGET_LIGHT|freetype.FT_LOAD_FORCE_AUTOHINT)
            g=f.glyph;b=g.bitmap; w=F.wid[ord('n')-F.first] if v=='A' else round(g.linearHoriAdvance/65536)
            a=np.array(b.buffer,np.uint8).reshape(b.rows,b.pitch)[:,:b.width] if b.rows else np.zeros((0,0),np.uint8)
            x0=max(0,g.bitmap_left); w=max(w,x0+b.width); ink=np.zeros((F.h,w),int); y0=F.asc-g.bitmap_top
            cut=max(0,y0+b.rows-F.h)+max(0,-y0)
            if cut: print('CLIPPED',v,n,c,cut)
            for r in range(b.rows):
                if 0<=y0+r<F.h: ink[y0+r,x0:x0+b.width]=(a[r].astype(int)+8)//17
            F.add(ord(c),ink)
        out=f'../build/{v}/{name}'; F.save(out); N=Font(out); heb={ord(c) for c in TEXT}
        assert (N.h,N.asc,N.first,N.default,N.size)==(O.h,O.asc,O.first,O.default,O.size)
        assert N.bits[:len(O.bits)]==O.bits and all(N.has(c) for c in heb)
        assert all(N.off[i]==O.off[i] and N.wid[i]==O.wid[i] for i in range(O.size) if i+O.first not in heb)
        print(v,n,'ok; maxw',O.maxw,'->',N.maxw,'bytes',os.path.getsize('../original/'+name),'->',os.path.getsize(out))
