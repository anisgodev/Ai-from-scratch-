import math,sys,os,html,subprocess
src,out=sys.argv[1],sys.argv[2]
s=open(src).read()
f=lambda v:f"{v:.1f}"
R={}
INK="#1b2333";MUT="#5b6577";BLUE="#1e3a8a";TEAL="#0f766e";ORA="#ea580c";ORANGE="#f59e0b";BG="#f6f8fb";LBL="#eef2ff"
def T(x,y,t,size=10.5,fill=INK,anchor="start",weight=None,extra=""):
    w=f' font-weight="{weight}"' if weight else ''
    return f'<text x="{f(x)}" y="{f(y)}" font-size="{size}" fill="{fill}" text-anchor="{anchor}"{w}{extra}>{t}</text>'
ARR=lambda i,col:f'<marker id="{i}" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 Z" fill="{col}"/></marker>'
def arrow(x1,y1,x2,y2,mk="m8",col=MUT,w=2):
    return f'<line x1="{f(x1)}" y1="{f(y1)}" x2="{f(x2)}" y2="{f(y2)}" stroke="{col}" stroke-width="{w}" marker-end="url(#{mk})"/>'
def grey(v):
    v=max(0,min(255,int(round(v))));return f"#{v:02x}{v:02x}{v:02x}"
# continuous fruit picture: u,v in [0,1] (v down) -> grey 0..255
def fruit(u,v,bright=0):
    bgc=232
    cx,cy,r=0.5,0.56,0.34
    d=math.hypot(u-cx,(v-cy)*1.05)
    val=bgc
    # stem
    if abs(u-0.51)<0.03 and 0.12<v<0.27: val=70
    # leaf (ellipse)
    lu,lv=u-0.62,v-0.19
    a=-0.5;x_=lu*math.cos(a)-lv*math.sin(a);y_=lu*math.sin(a)+lv*math.cos(a)
    if (x_/0.11)**2+(y_/0.05)**2<1: val=150
    if d<r:
        sh=math.hypot(u-0.40,v-0.44)/r
        val=95+120*max(0,1-sh)+20*(1-d/r)
    return max(0,min(255,val+bright))
def sample(n,fn):
    return [[fn((j+0.5)/n,(i+0.5)/n) for j in range(n)] for i in range(n)]
def draw(o,img,x,y,cell,stroke=None):
    for i,row in enumerate(img):
        for j,v in enumerate(row):
            o.append(f'<rect x="{f(x+j*cell)}" y="{f(y+i*cell)}" width="{f(cell+0.25)}" height="{f(cell+0.25)}" fill="{grey(v)}"/>')
    n=len(img)
    o.append(f'<rect x="{f(x)}" y="{f(y)}" width="{f(n*cell)}" height="{f(n*cell)}" fill="none" stroke="{stroke or INK}" stroke-width="1.2"/>')
# ---------- PIXELS ----------
o=[f'<defs>{ARR("m8",MUT)}</defs>']
img16=[[int(round(v)) for v in row] for row in sample(16,fruit)]
cell=12;x0,y0=20,30
draw(o,img16,x0,y0,cell)
o.append(T(x0+96,y0-10,"16 × 16 pixels",11,BLUE,"middle","800"))
pr,pc=8,3  # patch top-left
o.append(f'<rect x="{x0+pc*cell}" y="{y0+pr*cell}" width="{4*cell}" height="{4*cell}" fill="none" stroke="{ORA}" stroke-width="2.4"/>')
o.append(arrow(x0+(pc+4)*cell,y0+(pr+2)*cell,252,y0+(pr+2)*cell))
zx,zy,zc=258,40,38
for i in range(4):
    for j in range(4):
        v=img16[pr+i][pc+j]
        o.append(f'<rect x="{zx+j*zc}" y="{zy+i*zc}" width="{zc}" height="{zc}" fill="{grey(v)}" stroke="#ffffff" stroke-width="1"/>')
        o.append(T(zx+j*zc+zc/2,zy+i*zc+zc/2+4,str(v),11,"#ffffff" if v<150 else INK,"middle","700"))
o.append(f'<rect x="{zx}" y="{zy}" width="{4*zc}" height="{4*zc}" fill="none" stroke="{ORA}" stroke-width="2.4"/>')
o.append(T(zx+2*zc,zy-10,"the numbers inside",11,BLUE,"middle","800"))
o.append(T(zx+2*zc,zy+4*zc+18,"0 = black, 255 = white",10,MUT,"middle","700"))
cols=[("#e11d48","R"),("#16a34a","G"),("#2563eb","B")]
for k,(c,n) in enumerate(reversed(cols)):
    bx=480+k*22;by=40+(2-k)*0+ (2-k)*22-22
for k,(c,n) in enumerate(cols):
    bx=520-k*20;by=60+k*20
for k in range(3):
    c,n=cols[2-k];bx=540-k*22;by=40+k*22
    o.append(f'<rect x="{bx}" y="{by}" width="120" height="120" fill="{c}" fill-opacity="0.18" stroke="{c}" stroke-width="1.6"/>')
    for g in range(1,6):
        o.append(f'<line x1="{bx+g*20}" y1="{by}" x2="{bx+g*20}" y2="{by+120}" stroke="{c}" stroke-opacity="0.3"/>')
        o.append(f'<line x1="{bx}" y1="{by+g*20}" x2="{bx+120}" y2="{by+g*20}" stroke="{c}" stroke-opacity="0.3"/>')
    o.append(T(bx+8,by+16,n,13,c,"start","800"))
o.append(T(556,28,"colour: 3 channels",11,BLUE,"middle","800"))
o.append(T(556,222,"red, green, blue",10,MUT,"middle","700"))
R['PIXELS']="\n    ".join(o)
# ---------- CONV ----------
o=[]
im=[[0,0,0,10,10,10] for _ in range(6)]
flt=[[-1,0,1]]*3
fm=[[sum(im[r+i][c+j]*flt[i][j] for i in range(3) for j in range(3)) for c in range(4)] for r in range(4)]
c=30;ix,iy=30,40
for i in range(6):
    for j in range(6):
        v=im[i][j]
        o.append(f'<rect x="{ix+j*c}" y="{iy+i*c}" width="{c}" height="{c}" fill="{"#2b3445" if v==0 else "#f3f4f6"}" stroke="#9aa3b2" stroke-width="0.8"/>')
        o.append(T(ix+j*c+c/2,iy+i*c+c/2+4,str(v),11,"#ffffff" if v==0 else INK,"middle","700"))
o.append(f'<rect x="{ix+1*c}" y="{iy}" width="{3*c}" height="{3*c}" fill="{ORA}" fill-opacity="0.18" stroke="{ORA}" stroke-width="3"/>')
o.append(T(ix+3*c,iy-12,"image (6 × 6)",11.5,BLUE,"middle","800"))
o.append(T(245,iy+3*c+5,"×",24,MUT,"middle","800"))
fx,fy=270,iy+45
for i in range(3):
    for j in range(3):
        v=flt[i][j]
        o.append(f'<rect x="{fx+j*c}" y="{fy+i*c}" width="{c}" height="{c}" fill="{"#fde2e2" if v<0 else ("#dcfce7" if v>0 else "#ffffff")}" stroke="{ORA}" stroke-width="1"/>')
        o.append(T(fx+j*c+c/2,fy+i*c+c/2+4,"−1" if v<0 else str(v),11,INK,"middle","700"))
o.append(T(fx+45,fy-12,"filter (3 × 3)",11.5,ORA,"middle","800"))
o.append(T(395,iy+3*c+5,"=",24,MUT,"middle","800"))
ox_,oy_=425,iy+30
for i in range(4):
    for j in range(4):
        v=fm[i][j]
        o.append(f'<rect x="{ox_+j*c}" y="{oy_+i*c}" width="{c}" height="{c}" fill="{"#fff7e6" if v else "#ffffff"}" stroke="#9aa3b2" stroke-width="0.8"/>')
        o.append(T(ox_+j*c+c/2,oy_+i*c+c/2+4,str(v),11,"#9a5b00" if v else MUT,"middle","700"))
o.append(f'<rect x="{ox_+c}" y="{oy_}" width="{c}" height="{c}" fill="none" stroke="{ORA}" stroke-width="3"/>')
o.append(T(ox_+60,oy_-12,"feature map (4 × 4)",11.5,TEAL,"middle","800"))
o.append(T(ox_+60,oy_+4*c+20,"30 = edge found",10,"#9a5b00","middle","700"))
o.append(T(ix+3*c,iy+6*c+22,"dark (0) on the left, bright (10) on the right",10,MUT,"middle","700"))
R['CONV']="\n    ".join(o)
# ---------- FILTERS ----------
o=[]
N=32;img=sample(N,fruit)
def conv(m,k):
    n=len(m);return [[sum(m[r+i][cc+j]*k[i][j] for i in range(3) for j in range(3)) for cc in range(n-2)] for r in range(n-2)]
kv=[[-1,0,1]]*3;kh=[[-1,-1,-1],[0,0,0],[1,1,1]]
maps=[]
for k in (kv,kh):
    m=conv(img,k);mx=max(abs(v) for row in m for v in row)
    maps.append([[30+225*abs(v)/mx for v in row] for row in m])
cell=5.4
draw(o,img,40,30,cell);o.append(T(40+N*cell/2,20,"image",11.5,BLUE,"middle","800"))
for k,(m,t,kk) in enumerate(zip(maps,["vertical-edge filter","horizontal-edge filter"],[kv,kh])):
    x=270+k*215
    # dark map: invert so strong = bright on black
    draw(o,[[255-(255-v) for v in row] for row in [[v for v in r] for r in m]],x,30+cell,cell)
    o.append(T(x+(N-2)*cell/2,20,t,11.5,TEAL,"middle","800"))
for k,kk in enumerate(()):
    x=270+k*215+ (N-2)*cell/2-27;y=205-18
    for i in range(3):
        for j in range(3):
            v=kk[i][j]
            o.append(f'<rect x="{x+j*18}" y="{y+i*12-20}" width="18" height="12" fill="{"#fde2e2" if v<0 else ("#dcfce7" if v>0 else "#ffffff")}" stroke="#9aa3b2" stroke-width="0.6"/>')
            o.append(T(x+j*18+9,y+i*12-11,"−1" if v<0 else str(v),8,INK,"middle","700"))
R['FILTERS']="\n    ".join(o)
# ---------- POOL ----------
o=[f'<defs>{ARR("m8",MUT)}</defs>']
P=[[1,3,2,0],[4,6,1,1],[0,2,9,7],[1,1,3,5]]
bc=["#dbeafe","#dcfce7","#fef3c7","#fde2e2"];sc=["#2563eb","#16a34a","#d97706","#dc2626"]
c=38;px,py=60,20
for i in range(4):
    for j in range(4):
        b=(i//2)*2+j//2;v=P[i][j];mxv=max(P[(i//2)*2+a][(j//2)*2+bb] for a in (0,1) for bb in (0,1))
        o.append(f'<rect x="{px+j*c}" y="{py+i*c}" width="{c}" height="{c}" fill="{bc[b]}" stroke="#ffffff" stroke-width="1.5"/>')
        o.append(T(px+j*c+c/2,py+i*c+c/2+5,str(v),13,sc[b] if v==mxv else MUT,"middle","800" if v==mxv else None))
o.append(arrow(px+4*c+20,py+2*c,px+4*c+100,py+2*c))
o.append(T(px+4*c+60,py+2*c-10,"max of",10.5,MUT,"middle","700"));o.append(T(px+4*c+60,py+2*c+20,"each block",10.5,MUT,"middle","700"))
qx,qy=px+4*c+120,py+c
for i in range(2):
    for j in range(2):
        b=i*2+j;v=max(P[i*2+a][j*2+bb] for a in (0,1) for bb in (0,1))
        o.append(f'<rect x="{qx+j*c}" y="{qy+i*c}" width="{c}" height="{c}" fill="{bc[b]}" stroke="#ffffff" stroke-width="1.5"/>')
        o.append(T(qx+j*c+c/2,qy+i*c+c/2+5,str(v),13,sc[b],"middle","800"))
o.append(T(px+2*c,py+4*c+18,"feature map (4 × 4)",11,BLUE,"middle","800"))
o.append(T(qx+c,qy+2*c+18,"pooled (2 × 2)",11,TEAL,"middle","800"))
R['POOL']="\n    ".join(o)
# ---------- CNNARCH ----------
o=[f'<defs>{ARR("m8",MUT)}</defs>']
def slabs(o,x,y,size,n,col,fill,step):
    for k in range(n-1,-1,-1):
        o.append(f'<rect x="{f(x+k*step)}" y="{f(y-k*step)}" width="{f(size)}" height="{f(size)}" fill="{fill}" stroke="{col}" stroke-width="1"/>')
cy=120
blocks=[("input","1 @ 28×28","",15,1,0,BLUE,LBL,28),
        ("conv 3×3 + ReLU","8 @ 26×26","80",100,8,3.2,TEAL,"#ecfdf5",26),
        ("max pool 2×2","8 @ 13×13","0",205,8,3.2,ORA,"#fff7e6",13),
        ("conv 3×3 + ReLU","16 @ 11×11","1,168",290,16,2.0,TEAL,"#ecfdf5",11),
        ("max pool 2×2","16 @ 5×5","0",385,16,2.0,ORA,"#fff7e6",5)]
prev=None
for name,shape,params,x,n,step,col,fill,sz in blocks:
    size=sz*2.1
    slabs(o,x,cy-size/2,size,n,col,fill,step)
    right=x+size+(n-1)*step
    o.append(T(x+(size+(n-1)*step)/2,200,name,10,col,"middle","800"))
    o.append(T(x+(size+(n-1)*step)/2,216,shape,10,INK,"middle","700"))
    if params: o.append(T(x+(size+(n-1)*step)/2,232,f"{params} params",9.5,MUT,"middle"))
    if prev: o.append(arrow(prev+6,cy,x-6,cy))
    prev=right
# flatten bar
fx=prev+36;o.append(arrow(prev+6,cy,fx-6,cy))
o.append(f'<rect x="{fx}" y="{cy-70}" width="12" height="140" fill="{LBL}" stroke="{BLUE}" stroke-width="1"/>')
for k in range(1,14): o.append(f'<line x1="{fx}" y1="{cy-70+k*10}" x2="{fx+12}" y2="{cy-70+k*10}" stroke="{BLUE}" stroke-opacity="0.4"/>')
o.append(T(fx+6,200,"flatten",10,BLUE,"middle","800"));o.append(T(fx+6,216,"400",10,INK,"middle","700"))
dx=fx+85
for k in range(10):
    yy=cy-63+k*14;o.append(f'<line x1="{fx+12}" y1="{cy}" x2="{dx-6}" y2="{yy}" stroke="#c9d3e3" stroke-width="0.8"/>')
    o.append(f'<circle cx="{dx}" cy="{yy}" r="5.5" fill="#fff7e6" stroke="{ORA}" stroke-width="1.2"/>')
    o.append(T(dx+10,yy+3.5,str(k),8.5,MUT))
o.append(T(dx,200,"dense + softmax",10,ORA,"middle","800"));o.append(T(dx,216,"10",10,INK,"middle","700"));o.append(T(dx,232,"4,010 params",9.5,MUT,"middle"))
o.append(T(340,30,"total: 5,258 parameters",12,BLUE,"middle","800"))
R['CNNARCH']="\n    ".join(o)
# ---------- AUG ----------
o=[]
n=24;cell=4.5
def tf(kind):
    def g(u,v):
        if kind=="flip": return fruit(1-u,v)
        if kind=="rot":
            a=math.radians(20);uu=u-0.5;vv=v-0.5
            return fruit(0.5+uu*math.cos(a)-vv*math.sin(a),0.5+uu*math.sin(a)+vv*math.cos(a))
        if kind=="crop": return fruit(0.2+u*0.62,0.25+v*0.62)
        if kind=="dark": return fruit(u,v,-45)*0.9
        return fruit(u,v)
    return g
for k,(kind,lab) in enumerate((("orig","original"),("flip","flipped"),("rot","rotated 20°"),("crop","cropped + zoomed"),("dark","darker"))):
    x=22+k*132
    draw(o,sample(n,tf(kind)),x,20,cell,ORA if k==0 else None)
    o.append(T(x+n*cell/2,150,lab,10.5,BLUE if k==0 else MUT,"middle","800" if k==0 else "700"))
R['AUG']="\n    ".join(o)
# ---------- SOUND ----------
sr=8000;Ttot=0.9;Ns=int(sr*Ttot)
wav=[];ph=0
for i in range(Ns):
    t=i/sr
    if t<0.3: fr=300
    elif t<0.6: fr=700
    else: fr=1000+(t-0.6)/0.3*1500
    ph+=2*math.pi*fr/sr
    seg=t%0.3;env=min(1,seg/0.02,(0.3-seg)/0.02)
    wav.append(env*(math.sin(ph)+ 0))
o=[]
ox,oy,W,H=60,20,580,80
o.append(f'<rect x="{ox}" y="{oy}" width="{W}" height="{H}" fill="{BG}" stroke="{INK}" stroke-width="1.2"/>')
cols=290;top=[];bot=[]
for k in range(cols):
    seg=wav[k*Ns//cols:(k+1)*Ns//cols];x=ox+(k+0.5)*W/cols
    top.append((x,oy+H/2-max(seg)/1.4*H/2));bot.append((x,oy+H/2-min(seg)/1.4*H/2))
o.append('<path d="M'+" L".join(f"{f(x)},{f(y)}" for x,y in top+bot[::-1])+f' Z" fill="{BLUE}" fill-opacity="0.75"/>')
o.append(T(ox-8,oy+H/2+4,"air",9.5,MUT,"end"));o.append(T(ox-8,oy+H/2+16,"pressure",9.5,MUT,"end"))
o.append(T(ox+W/2,oy-6,"waveform: 7,200 samples (8,000 per second)",10.5,BLUE,"middle","800"))
# spectrogram
fl,hop=256,128;frames=(Ns-fl)//hop+1;nb=64
win=[0.5-0.5*math.cos(2*math.pi*i/(fl-1)) for i in range(fl)]
cosT=[[math.cos(2*math.pi*b*2*i/fl) for i in range(fl)] for b in range(nb)]
sinT=[[math.sin(2*math.pi*b*2*i/fl) for i in range(fl)] for b in range(nb)]
S=[]
for fi in range(frames):
    x_=[wav[fi*hop+i]*win[i] for i in range(fl)]
    col=[]
    for b in range(nb):
        re=sum(a*c_ for a,c_ in zip(x_,cosT[b]));im_=sum(a*c_ for a,c_ in zip(x_,sinT[b]))
        col.append(20*math.log10(math.hypot(re,im_)+1e-3))
    S.append(col)
mx=max(max(c_) for c_ in S);lo=mx-55
sy,SH=135,130
cw=W/frames;ch=SH/nb
def heat(t):
    t=max(0,min(1,t))
    stops=[(0,(15,23,42)),(0.45,(30,58,138)),(0.75,(234,88,12)),(1,(254,240,138))]
    for (a,ca),(b,cb) in zip(stops,stops[1:]):
        if t<=b:
            r=(t-a)/(b-a);return "#%02x%02x%02x"%tuple(int(ca[i]+(cb[i]-ca[i])*r) for i in range(3))
for fi in range(frames):
    for b in range(nb):
        t=(S[fi][b]-lo)/(mx-lo)
        o.append(f'<rect x="{f(ox+fi*cw)}" y="{f(sy+SH-(b+1)*ch)}" width="{f(cw+0.3)}" height="{f(ch+0.3)}" fill="{heat(t)}"/>')
o.append(f'<rect x="{ox}" y="{sy}" width="{W}" height="{SH}" fill="none" stroke="{INK}" stroke-width="1.2"/>')
for hz in (0,1000,2000,3000,4000):
    y=sy+SH-hz/4000*SH;o.append(T(ox-6,y+3.5,f"{hz:,}",9.5,MUT,"end"))
o.append(T(ox-44,sy+SH/2,"frequency (Hz)",10,INK,"middle",extra=f' transform="rotate(-90 {ox-44} {sy+SH/2})"'))
for tt in (0,0.3,0.6,0.9):
    x=ox+tt/Ttot*W;o.append(T(x,sy+SH+14,f"{tt:.1f}",9.5,MUT,"middle"))
o.append(T(ox+W/2,sy+SH+28,"time (seconds)",10,INK,"middle"))
o.append(T(ox+W/2,sy-8,"spectrogram",10.5,BLUE,"middle","800"))
for tt,hz,t in ((0.15,300,"low note"),(0.45,700,"higher note"),(0.75,1750,"rising whistle")):
    x=ox+tt/Ttot*W;y=sy+SH-hz/4000*SH-(10 if hz<1000 else 26)
    o.append(T(x,y,t,10,"#ffffff","middle","800",' stroke="#0f172a" stroke-width="3" paint-order="stroke"'))
R['SOUND']="\n    ".join(o)
# ---------- COVER ----------
o=[]
n=10;c=22;x0,y0=40,30
for i in range(n):
    for j in range(n):
        v=fruit((j+0.5)/n,(i+0.5)/n)
        o.append(f'<rect x="{x0+j*c}" y="{y0+i*c}" width="{c-2}" height="{c-2}" rx="3" fill="#ffffff" fill-opacity="{0.12+0.5*(1-v/255):.2f}"/>')
o.append(f'<rect x="{x0+3*c-3}" y="{y0+4*c-3}" width="{3*c+4}" height="{3*c+4}" rx="5" fill="none" stroke="#fb923c" stroke-width="4"/>')
o.append(f'<path d="M{x0+6*c+4},{y0+5.5*c} L{300},{y0+5.5*c}" stroke="#fb923c" stroke-width="3"/>')
for i in range(4):
    for j in range(4):
        o.append(f'<rect x="{300+j*20}" y="{y0+3.5*c+i*20}" width="17" height="17" rx="3" fill="{"#fb923c" if (i,j)==(1,1) else "#ffffff"}" fill-opacity="{1 if (i,j)==(1,1) else 0.35}"/>')
R['COVERART']="\n    ".join(o)
# ---------- CODE ----------
d=os.path.dirname(os.path.abspath(out));fp=os.path.join(d,'conv_demo.py')
lines=[]
for ln in open(fp).read().rstrip().split('\n'):
    e=html.escape(ln)
    if '#' in ln:
        i=e.index('#'); e=e[:i]+'<span class="c">'+e[i:]+'</span>'
    lines.append(e)
R['CODE']="\n".join(lines)
R['OUTPUT']=html.escape(subprocess.run([sys.executable,'-I',fp],capture_output=True,text=True,check=True).stdout.rstrip())
for k,v in R.items():
    assert '{{'+k+'}}' in s,k; s=s.replace('{{'+k+'}}',v)
assert '{{' not in s
open(out,'w').write(s);print('ok',fm[0])
