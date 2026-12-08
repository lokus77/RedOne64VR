"""Mod de recursos: cabina del ala-X con suelo, laterales prolongados y mamparo trasero (Y positiva = abajo).

Uso: python suelo_ala_x.py <rogue_squadron.z64 USA 1.0> <carpeta del repo> <carpeta de salida suelo-ala-x>"""
import json, struct, sys, zlib
from pathlib import Path
u=lambda b,o:struct.unpack_from('>I',b,o)[0]; u2=lambda b,o:struct.unpack_from('>H',b,o)[0]
def caras(b,off):
    fo,fc=u(b,off+8),u(b,off+12); o=fo; r=[]
    for i in range(fc):
        fl=u(b,o); w2=u(b,o+4); sz=(b[o+4]&0x3f)*4; nv=4 if fl&8 else 3; p=o+20; f=dict(o=o,sz=sz,fl=fl,w2=w2,mat=u2(b,o+8),x=u2(b,o+10),idx=[u2(b,o+12+2*k) for k in range(nv)],col=None,uv=None)
        if w2&0x2000: f['n']=[u2(b,p+2*k) for k in range(nv)]; p+=8
        if fl&0x20: n=nv if fl&0x10 else 1; f['col']=[u(b,p+4*k) for k in range(n)]; p+=4*n
        if fl&4: f['uv']=[struct.unpack_from('>hh',b,p+4*k) for k in range(nv)]; p+=4*nv
        r.append(f); o+=sz or p-o
    return r,o
def parte(b,o):
    n=u(b,o+0x14); vo=u(b,o+0x24); fg=u(b,o+0x20); fs,fin=caras(b,fg)
    return dict(o=o,n=n,vo=vo,fg=fg,v=[struct.unpack_from('>4h',b,vo+8*i) for i in range(n)],f=fs,ffin=fin)
def hob(b):
    R=[]
    for oi in range(u2(b,0)):
        ob=8+oi*0x74; p0=u(b,ob+0x14); offs=[u(b,p0+8+8*i) for i in range(u2(b,p0))]; nodes=[]
        for o in offs: nodes.append(dict(o=o,par=offs.index(u(b,o+8)) if u(b,o+8) in offs else -1,m=struct.unpack_from('>12f',b,o+0x1c),fl=u(b,o+0x4c),piv=struct.unpack_from('>3f',b,o+0x50),pos=struct.unpack_from('>3f',b,o+0x78),q=struct.unpack_from('>4f',b,o+0x68)))
        lods=[]
        for k in range(4):
            pre=u(b,ob+0x18+4*k)
            if not pre: continue
            tot=u2(b,pre+2); p=pre+4; nd=fd=0; L=[[] for _ in offs]
            while fd<tot and nd<len(offs):
                v=u(b,p); p+=4
                if v: L[nd].append(parte(b,v)); fd+=1
                else: nd+=1
            lods.append(L)
        nm={}; n1=u(b,ob+0x2c)
        while n1 and u(b,n1): nm[u(b,n1)]=b[n1+4:n1+10].split(b'\0')[0].decode(); n1+=12
        R.append(dict(nom=b[ob:ob+16].split(b'\0')[0].decode(),nodes=nodes,lods=lods,nm=nm,ob=ob))
    return R
ROM, REPO, OUT = Path(sys.argv[1]).read_bytes(), Path(sys.argv[2]), Path(sys.argv[3])
sys.path.insert(0, str(REPO / 'tools/re'))
import extract_speech_table as x
original=next(x.load_asset_bytes(ROM,e) for _,q,e in x.walk_data_blob(ROM) if q.endswith('pl_crafts/c_xwg_HOB'))
b=bytearray(original); p=hob(bytes(b))[0]['lods'][0][0][0]
OJO=(0,-1597,-2022); V=list(p['v']); cara=bytearray(b[p['f'][0]['o']:p['ffin']]); n=len(p['f']); W2=0xf0c714b; ya={}
assert p['f'][72]['w2']==W2
def vert(q):
    q=tuple(round(x) for x in q)
    if q not in ya: ya[q]=len(V); V.append(q+(0,))
    return ya[q]
def quad(q,g,uv,mat):
    """q: 4 puntos en orden alrededor; g: gris por vertice; la cara mira al ojo"""
    global n
    a,c,d=q[0],q[1],q[2]; e=[c[i]-a[i] for i in range(3)]; f=[d[i]-a[i] for i in range(3)]
    N=(e[1]*f[2]-e[2]*f[1],e[2]*f[0]-e[0]*f[2],e[0]*f[1]-e[1]*f[0])
    if sum(N[i]*(OJO[i]-a[i]) for i in range(3))<0: q,g,uv=q[::-1],g[::-1],uv[::-1]
    r=struct.pack('>IIHH',0x47c,W2,mat,0)+struct.pack('>4H',*[vert(x) for x in q])+struct.pack('>4H',63,63,63,63)
    r+=b''.join(struct.pack('>I',int(x)*0x01010100) for x in g)+b''.join(struct.pack('>hh',*x) for x in uv); assert len(r)==60
    cara.extend(r); n+=1
def malla(P,nu,nv,gris,mat,uv=lambda i,j:((31,31),(4064,31),(4064,4064),(31,4064))):
    for i in range(nu):
        for j in range(nv):
            e=[(i/nu,j/nv),((i+1)/nu,j/nv),((i+1)/nu,(j+1)/nv),(i/nu,(j+1)/nv)]; quad([P(*x) for x in e],[gris(*x) for x in e],list(uv(i,j)),mat)
ZF=-3000; mez=lambda a,c,t:a+(c-a)*t
def ancho(z): return 809 if z>=-809 else mez(809,995,(z+809)/(-1974+809))
ZS=[0,-809,-1391,-1974,-2487,ZF]
centro=lambda s:1-abs(2*s-1)
for k in range(5): # suelo: mas claro en el centro y hacia el asiento
    z0,z1=ZS[k],ZS[k+1]
    malla(lambda s,t,z0=z0,z1=z1:((2*s-1)*mez(ancho(z0),ancho(z1),t),5,mez(z0,z1,t)),4,1,lambda s,t,k=k:mez(0x18,0x70,centro(s)),13)
za=-1974; xb=ancho(ZF); dx=xb-995
for m in(-1,1): # laterales y repisa, desde el corte del modelo hasta el fondo
    malla(lambda s,t,m=m:(m*(mez(995,xb,s)+108*t),5-658*t,mez(za,ZF,s)),1,1,lambda s,t:0xcf*t,8,lambda i,j:((31,64),(4064,64),(4064,4032),(31,4032)))
    malla(lambda s,t,m=m:(m*mez(mez(1103,1103+dx,s),mez(1639,1639+dx,s),t),mez(-653,-754,t),mez(za,ZF,s)),2,1,lambda s,t:0x48,13)
xs=1639+dx; YA=-1350
def fondo(s,t): # mamparo: de los pies a la altura de los hombros
    y=mez(5,YA,t); w=xb+108*min(1,(5-y)/658) if y>-653 else 0
    return ((2*s-1)*w,y,ZF)
malla(lambda s,t:((2*s-1)*(xb+108*t),5-658*t,ZF),3,1,lambda s,t:mez(0x18,0x80,t),8,lambda i,j:((31,64),(4064,64),(4064,4032),(31,4032)))
malla(lambda s,t:((2*s-1)*mez(xs,xs*0.8,t),mez(-653,YA,t),ZF),4,1,lambda s,t:mez(0x70,0x40,t),13)
while len(b)%16: b.append(0)
fo=len(b); b+=cara
while len(b)%8: b.append(0)
vo=len(b); b+=b''.join(struct.pack('>4h',*v) for v in V)
while len(b)%16: b.append(0)
struct.pack_into('>II',b,p['fg']+8,fo,n); struct.pack_into('>I',b,p['o']+0x14,len(V)); struct.pack_into('>I',b,p['o']+0x24,vo)
q=hob(bytes(b))[0]['lods'][0][0][0]; assert len(q['f'])==n and q['v'][:p['n']]==p['v'] and q['ffin']-fo==len(cara)


def bps(a, b):
    """Parche BPS: lo que el original ya tiene se copia de la copia del jugador; solo viaja lo nuevo."""
    def num(n):
        o = bytearray()
        while True:
            v = n & 0x7F; n >>= 7
            if not n: o.append(v | 0x80); return bytes(o)
            o.append(v); n -= 1
    d = bytearray(b'BPS1' + num(len(a)) + num(len(b)) + num(0)); K = 8; idx = {}
    for i in range(len(a) - K + 1): idx.setdefault(a[i:i + K], []).append(i)
    i = src = 0; lit = bytearray()
    def suelta():
        if lit: d.extend(num((len(lit) - 1) << 2 | 1) + lit); lit.clear()
    while i < len(b):
        mejor = (0, 0)
        for q in idx.get(b[i:i + K], [])[:400] + ([i] if i < len(a) else []):
            n = 0
            while i + n < len(b) and q + n < len(a) and a[q + n] == b[i + n]: n += 1
            mejor = max(mejor, (n, q == i, q)) if n > mejor[0] else mejor
        if mejor[0] >= K:
            suelta(); n, q = mejor[0], mejor[2]
            if q == i: d.extend(num((n - 1) << 2))
            else: d.extend(num((n - 1) << 2 | 2) + num(abs(q - src) << 1 | (q < src))); src = q + n
            i += n
        else: lit.append(b[i]); i += 1
    suelta(); d += struct.pack('<II', zlib.crc32(a), zlib.crc32(b))
    return bytes(d + struct.pack('<I', zlib.crc32(d)))


(OUT / 'assets/pl_crafts').mkdir(parents=True, exist_ok=True)
parche = bps(original, bytes(b)); (OUT / 'assets/pl_crafts/c_xwg_HOB.bps').write_bytes(parche)
(OUT / 'mod.json').write_text(json.dumps(dict(game_id='rs64', id='suelo-ala-x', display_name='X-wing cockpit floor',
    description="Closes the floor and the back of the X-wing's cockpit, open in the original game. / Cierra el suelo y la parte trasera de la cabina del ala-X.",
    version='1.0.0', authors=['LoKuS'], minimum_recomp_version='0.0.0', enabled_by_default=True), ensure_ascii=False, indent=1) + '\n', encoding='utf8', newline='\n')
if len(sys.argv) > 4: Path(sys.argv[4]).write_bytes(b)
print('caras', len(p['f']), '->', n, 'bytes', len(b), 'parche', len(parche))
