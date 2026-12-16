"""Read / extend / write Rockbox RB12 fonts. Existing glyph bytes are never altered."""
import struct, numpy as np
class Font:
    def __init__(s,path):
        d=open(path,'rb').read(); assert d[:4]==b'RB12'
        (s.maxw,s.h,s.asc,s.depth,s.first,s.default,s.size,nb,no,nw)=struct.unpack('<4H6I',d[4:36])
        assert s.depth==1 and no==nw==s.size
        s.bits=bytearray(d[36:36+nb]); s.long=nb>=0xFFDB; a=4 if s.long else 2
        p=36+(nb+a-1)//a*a
        s.off=list(struct.unpack_from('<%d%s'%(no,'I' if s.long else 'H'),d,p)); p+=no*a
        s.wid=bytearray(d[p:p+nw]); assert p+nw==len(d),(p+nw,len(d))
    def has(s,c):
        i=c-s.first; return 0<=i<s.size and (s.off[i]!=s.off[s.default-s.first] or c==s.default)
    def glyph(s,c):
        "ink coverage 0..15, h x w"
        i=c-s.first
        if not 0<=i<s.size: i=s.default-s.first
        w=s.wid[i]; n=(w*s.h+1)//2; b=np.frombuffer(bytes(s.bits[s.off[i]:s.off[i]+n]),np.uint8)
        return 15-np.stack([b&15,b>>4],1).ravel()[:w*s.h].reshape(s.h,w)
    def add(s,c,ink):
        assert not s.has(c) and ink.shape[0]==s.h and s.first<=c<s.first+s.size
        v=(15-ink.astype(np.uint8)).ravel()
        if len(v)%2: v=np.append(v,0)
        i=c-s.first; s.off[i]=len(s.bits); s.wid[i]=ink.shape[1]
        s.bits+=(v[0::2]|(v[1::2]<<4)).astype(np.uint8).tobytes(); s.maxw=max(s.maxw,ink.shape[1])
    def save(s,path):
        nb=len(s.bits); lng=nb>=0xFFDB; a=4 if lng else 2
        with open(path,'wb') as f:
            f.write(b'RB12'+struct.pack('<4H6I',s.maxw,s.h,s.asc,s.depth,s.first,s.default,s.size,nb,s.size,s.size))
            f.write(s.bits); f.write(b'\0'*(-nb%a))
            f.write(struct.pack('<%d%s'%(s.size,'I' if lng else 'H'),*s.off)); f.write(s.wid)
