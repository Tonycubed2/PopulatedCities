import sys;sys.path.insert(0,sys.argv[1]);from nav import *
import nav
from collections import Counter
P=sys.argv[2]
f=open(P,'rb').read();c=Counter();ov=[];edid={}
def walk(p,e,ctx):
    while p<e:
        s=f[p:p+4];z=struct.unpack_from('<I',f,p+4)[0]
        if s==b'GRUP':
            l,t=struct.unpack_from('<II',f,p+8);walk(p+24,p+z,ctx+[(t,l)]);p+=z;continue
        fl,fid=struct.unpack_from('<II',f,p+8);d=f[p+24:p+24+z]
        if fl&0x40000:d=zlib.decompress(d[4:])
        sd=list(subs(d));new=fid>>24>=2;c[(s.decode(),'new' if new else 'ovr')]+=1
        e_=next((x[:-1].decode('latin1') for t,x in sd if t==b'EDID'),'')
        R[fid]=(s.decode(),fl,e_,sd,ctx);p+=24+z
R={}
walk(24+struct.unpack_from('<I',f,4)[0],len(f),[])
if __name__=='__main__':
    print(sorted(c.items()))
    print([(hex(k),v[0],v[2]) for k,v in R.items() if k>>24<2 and v[0] not in('CELL','WRLD','NAVM')][:60])
    print('exterior new refs that are doors w teleport:')
    for k,v in R.items():
        if v[0]=='REFR':
            sd=dict(v[3])
            if b'XTEL' in sd:
                x=struct.unpack_from('<I6f',sd[b'XTEL']);dest=R.get(x[0])
                print(hex(k),hex(v[1]),'cell',[hex(b) for a,b in v[4] if a in(6,)],'base',hex(struct.unpack('<I',sd[b'NAME'])[0]),'->',hex(x[0]),dest and [hex(b) for a,b in dest[4] if a==6],'pos',[round(q) for q in struct.unpack('<6f',sd[b'DATA'])[:3]])
