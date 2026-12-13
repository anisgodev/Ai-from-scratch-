# Figures for Module 7. Usage: python3 build/gen-module-07-figures.py <src.html> <out.html>
import math,random,time
def ring_data():
    r=random.Random(4);D=[]
    for i in range(160):
        if i%2==0: rad=r.uniform(0,0.45);lab=0
        else: rad=r.uniform(0.65,1.0);lab=1
        a=r.uniform(0,2*math.pi);D.append(((rad*math.cos(a)+r.gauss(0,.04),rad*math.sin(a)+r.gauss(0,.04)),lab))
    return D
sg=lambda z:1/(1+math.exp(-max(-40,min(40,z))))
def train_net(D,H=8,epochs=1500,lr=0.1,seed=1):
    r=random.Random(seed)
    W1=[[r.gauss(0,1) for _ in range(2)] for _ in range(H)];b1=[0.0]*H;W2=[r.gauss(0,1)/math.sqrt(H) for _ in range(H)];b2=0.0
    P=[W1,b1,W2,[b2]]
    # Adam
    params=[('W1',j,k) for j in range(H) for k in range(2)]+[('b1',j) for j in range(H)]+[('W2',j) for j in range(H)]+[('b2',)]
    m={p:0 for p in params};v={p:0 for p in params};hist=[]
    for ep in range(1,epochs+1):
        g={p:0 for p in params};L=0
        for (x0,x1),y in D:
            h=[math.tanh(W1[j][0]*x0+W1[j][1]*x1+b1[j]) for j in range(H)]
            p=sg(sum(W2[j]*h[j] for j in range(H))+b2);L+=-math.log(max(1e-12,p if y else 1-p))
            d=p-y
            for j in range(H):
                dz=d*W2[j]*(1-h[j]**2);g[('W2',j)]+=d*h[j];g[('W1',j,0)]+=dz*x0;g[('W1',j,1)]+=dz*x1;g[('b1',j)]+=dz
            g[('b2',)]+=d
        hist.append(L/len(D))
        for q in params:
            gg=g[q]/len(D);m[q]=0.9*m[q]+0.1*gg;v[q]=0.999*v[q]+0.001*gg*gg
            st=lr*(m[q]/(1-0.9**ep))/(math.sqrt(v[q]/(1-0.999**ep))+1e-8)
            if q[0]=='W1': W1[q[1]][q[2]]-=st
            elif q[0]=='b1': b1[q[1]]-=st
            elif q[0]=='W2': W2[q[1]]-=st
            else: b2-=st
    def pred(x0,x1):
        h=[math.tanh(W1[j][0]*x0+W1[j][1]*x1+b1[j]) for j in range(H)]
        return sg(sum(W2[j]*h[j] for j in range(H))+b2)
    return pred,hist
def train_logreg(D,epochs=2000,lr=0.5):
    w0=w1=b=0
    for ep in range(epochs):
        g0=g1=gb=0
        for (x0,x1),y in D:
            d=sg(w0*x0+w1*x1+b)-y;g0+=d*x0;g1+=d*x1;gb+=d
        n=len(D);w0-=lr*g0/n;w1-=lr*g1/n;b-=lr*gb/n
    return lambda x0,x1:sg(w0*x0+w1*x1+b)
import sys,os,html,subprocess
src,out=sys.argv[1],sys.argv[2]
s=open(src).read()
f=lambda v:f"{v:.1f}"
R={}
INK="#1b2333";MUT="#5b6577";BLUE="#1e3a8a";TEAL="#0f766e";ORA="#ea580c"
APPLE="#c62828";ORANGE="#f59e0b";BG="#f6f8fb";LBL="#eef2ff"
sg=lambda z:1/(1+math.exp(-z))
def T(x,y,t,size=10.5,fill=INK,anchor="start",weight=None,extra=""):
    w=f' font-weight="{weight}"' if weight else ''
    return f'<text x="{f(x)}" y="{f(y)}" font-size="{size}" fill="{fill}" text-anchor="{anchor}"{w}{extra}>{t}</text>'
def halo(x,y,t,size=10.5,fill=INK,anchor="middle",weight="700"):
    return T(x,y,t,size,fill,anchor,weight,' stroke="#ffffff" stroke-width="4" paint-order="stroke"')
def axes(o,ox,oy,W,H,xr,yr,xt,yt,xl,yl,xfmt="{:.1f}",yfmt="{:.1f}",grid=False):
    o.append(f'<rect x="{ox}" y="{oy}" width="{W}" height="{H}" fill="{BG}" stroke="{INK}" stroke-width="1.2"/>')
    P=lambda x,y:(ox+(x-xr[0])/(xr[1]-xr[0])*W, oy+H-(y-yr[0])/(yr[1]-yr[0])*H)
    for v in xt:
        x,_=P(v,yr[0]);o.append(T(x,oy+H+13,xfmt.format(v),9.5,MUT,"middle"))
    for v in yt:
        _,y=P(xr[0],v);o.append(T(ox-5,y+3.5,yfmt.format(v),9.5,MUT,"end"))
    if xl: o.append(T(ox+W/2,oy+H+28,xl,10.5,INK,"middle"))
    if yl: o.append(T(ox-30,oy+H/2,yl,10.5,INK,"middle",extra=f' transform="rotate(-90 {f(ox-30)} {f(oy+H/2)})"'))
    return P
ARR=lambda i,col:f'<marker id="{i}" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 Z" fill="{col}"/></marker>'
def line(x1,y1,x2,y2,col=MUT,w=1.6,mk=None,dash=None):
    m=f' marker-end="url(#{mk})"' if mk else ''
    d=f' stroke-dasharray="{dash}"' if dash else ''
    return f'<line x1="{f(x1)}" y1="{f(y1)}" x2="{f(x2)}" y2="{f(y2)}" stroke="{col}" stroke-width="{w}"{m}{d}/>'
def circ(x,y,r,fill,stroke=BLUE,w=1.8):
    return f'<circle cx="{f(x)}" cy="{f(y)}" r="{r}" fill="{fill}" stroke="{stroke}" stroke-width="{w}"/>'
def rbox(x,y,w,h,fill,stroke,rx=10):
    return f'<rect x="{f(x)}" y="{f(y)}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="1.6"/>'
# ---------- NEURON ----------
o=[f'<defs>{ARR("na",MUT)}</defs>']
ins=[("weight","2.00",70),("colour","0.90",160)]
for name,val,y in ins:
    o.append(rbox(20,y-20,100,40,LBL,BLUE))
    o.append(T(70,y-3,name,10.5,BLUE,"middle","700"));o.append(T(70,y+12,val,10.5,BLUE,"middle"))
o.append(rbox(20,195,100,26,"#ffffff","#c9d3e3"));o.append(T(70,212,"bias  b = −3.5",10,MUT,"middle","700"))
cx,cy=290,115
o.append(line(120,70,cx-42,cy-14,MUT,1.8,"na"));o.append(halo(195,78,"× (−1)",11,BLUE))
o.append(line(120,160,cx-42,cy+14,MUT,1.8,"na"));o.append(halo(195,160,"× 10",11,BLUE))
o.append(f'<path d="M120,208 C200,208 230,170 {cx-30},{cy+32}" fill="none" stroke="{MUT}" stroke-width="1.6" marker-end="url(#na)"/>')
o.append(circ(cx,cy,42,"#ffffff",BLUE,2))
o.append(T(cx,cy-6,"Σ",24,BLUE,"middle","800"));o.append(T(cx,cy+16,"z = 3.5",10.5,BLUE,"middle","700"))
o.append(T(cx,cy-52,"1 · weigh and sum",10.5,MUT,"middle","700"))
o.append(line(cx+42,cy,410,cy,MUT,1.8,"na"))
o.append(rbox(412,cy-34,110,68,"#ecfdf5",TEAL))
P=lambda z,a:(422+(z+6)/12*90,cy+22-a*44)
o.append('<path d="M'+" L".join(f"{f(P(z/10,sg(z/10))[0])},{f(P(z/10,sg(z/10))[1])}" for z in range(-60,61))+f'" fill="none" stroke="{TEAL}" stroke-width="2.2"/>')
o.append(T(467,cy-46,"2 · activate: σ(z)",10.5,MUT,"middle","700"))
o.append(line(522,cy,575,cy,MUT,1.8,"na"))
o.append(rbox(577,cy-26,76,52,"#fff7e6",ORANGE))
o.append(T(615,cy-5,"a = 0.97",11,"#9a5b00","middle","800"));o.append(T(615,cy+12,"orange",10.5,"#9a5b00","middle","700"))
o.append(T(615,cy+44,"output",10.5,MUT,"middle","700"))
R['NEURON']="\n    ".join(o)
# ---------- XOR ----------
o=[]
pts=[((0,0),0),((0,1),1),((1,0),1),((1,1),0)]
def mark(o,x,y,l):
    if l: o.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="9" fill="{ORA}" stroke="#fff" stroke-width="1.5"/>')
    else: o.append(f'<rect x="{f(x-8)}" y="{f(y-8)}" width="16" height="16" rx="2" fill="{BLUE}" stroke="#fff" stroke-width="1.5"/>')
P=axes(o,70,30,220,190,(-0.25,1.25),(-0.25,1.25),[0,1],[0,1],"x1 (ginger)","x2 (chili)","{:.0f}","{:.0f}")
o.append(T(180,18,"Input space: no line works",12,BLUE,"middle","800"))
for (a,b),l in pts:
    x,y=P(a,b);mark(o,x,y,l)
for (x1,y1,x2,y2) in ((-0.2,0.55,1.2,0.8),(0.35,-0.2,0.75,1.2)):
    a,b=P(x1,y1);c,d=P(x2,y2);o.append(line(a,b,c,d,"#9aa3b2",1.4,dash="5 4"))
hv={(a,b):(sg(20*a+20*b-10),sg(20*a+20*b-30)) for (a,b),_ in pts}
o.append(f'<defs>{ARR("xa",MUT)}</defs>')
o.append(line(305,125,365,125,MUT,2,"xa"));o.append(T(335,113,"hidden",10,MUT,"middle","700"));o.append(T(335,146,"layer",10,MUT,"middle","700"))
P=axes(o,420,30,220,190,(-0.25,1.25),(-0.25,1.25),[0,1],[0,1],"h1 (OR)","h2 (AND)","{:.0f}","{:.0f}")
o.append(T(530,18,"Hidden space: one line works",12,TEAL,"middle","800"))
a,b=P(-0.25,-0.25+0.75);c,d=P(1.25,1.25-0.75)
a,b=P(0.25,-0.25);c,d=P(1.25,0.75)
o.append(line(a,b,c,d,TEAL,2.4))
seen={}
for (a0,b0),l in pts:
    h1,h2=hv[(a0,b0)];x,y=P(round(h1,3),round(h2,3))
    k=(round(h1),round(h2));n=seen.get(k,0);seen[k]=n+1
    mark(o,x+(n*14 if k==(1,0) else 0),y-(n*14 if k==(1,0) else 0),l)
x,y=P(1,0);o.append(T(x+4,y+24,"(0,1) and (1,0)",9.5,MUT,"middle","700"))
x,y=P(0,0);o.append(T(x+14,y+4,"(0,0)",9.5,MUT,"start","700"))
x,y=P(1,1);o.append(T(x-14,y+4,"(1,1)",9.5,MUT,"end","700"))
o.append(f'<circle cx="270" cy="255" r="6" fill="{ORA}"/>');o.append(T(281,259,"XOR = 1",10,INK))
o.append(f'<rect x="354" y="249" width="12" height="12" rx="2" fill="{BLUE}"/>');o.append(T(372,259,"XOR = 0",10,INK))
R['XOR']="\n    ".join(o)
# ---------- ACT ----------
o=[]
acts=[("Sigmoid",sg,lambda z:sg(z)*(1-sg(z)),(-0.2,1.1),[0,0.5,1]),
      ("Tanh",math.tanh,lambda z:1-math.tanh(z)**2,(-1.2,1.2),[-1,0,1]),
      ("ReLU",lambda z:max(0,z),lambda z:1.0 if z>0 else 0.0,(-0.5,4.2),[0,2,4])]
for k,(name,fn,dfn,yr,yt) in enumerate(acts):
    ox=50+k*220;oy=30;W=170;H=150
    P=axes(o,ox,oy,W,H,(-4,4),yr,[-4,-2,0,2,4],yt,"z",None,"{:.0f}","{:g}")
    o.append(T(ox+W/2,oy-10,name,12.5,BLUE,"middle","800"))
    x0,_=P(0,yr[0]);_,y0=P(-4,0);_,yt0=P(0,yr[1])
    o.append(line(ox,y0,ox+W,y0,"#c9d3e3",1));o.append(line(x0,oy,x0,oy+H,"#c9d3e3",1))
    zs=[i/20 for i in range(-80,81)]
    o.append('<path d="M'+" L".join(f"{f(P(z,fn(z))[0])},{f(P(z,fn(z))[1])}" for z in zs)+f'" fill="none" stroke="{BLUE}" stroke-width="2.4"/>')
    if name=="ReLU":
        segs=[[z for z in zs if z<=0],[z for z in zs if z>0]]
        for sgm in segs:
            o.append('<path d="M'+" L".join(f"{f(P(z,dfn(z))[0])},{f(P(z,dfn(z))[1])}" for z in sgm)+f'" fill="none" stroke="{ORA}" stroke-width="2" stroke-dasharray="5 3"/>')
    else:
        o.append('<path d="M'+" L".join(f"{f(P(z,dfn(z))[0])},{f(P(z,dfn(z))[1])}" for z in zs)+f'" fill="none" stroke="{ORA}" stroke-width="2" stroke-dasharray="5 3"/>')
o.append(line(250,218,272,218,BLUE,2.4));o.append(T(278,222,"function",10,INK))
o.append(line(350,218,372,218,ORA,2,dash="5 3"));o.append(T(378,222,"its slope",10,INK))
R['ACT']="\n    ".join(o)
# ---------- NET ----------
o=[f'<defs>{ARR("ta",MUT)}</defs>']
IN=[(90,95,"weight","2.00"),(90,205,"colour","0.90")]
HID=[(330,80,"h1","3.5","z = 3.5"),(330,220,"h2","0","z = −0.6")]
OUT=(560,150)
W1=[[-1,10],[2,-4]];b1=[-3.5,-1];W2=[1.2,-0.8]
lab_pos={(0,0):(205,72),(0,1):(160,130),(1,0):(160,168),(1,1):(205,228)}
for j,(hx,hy,_,_,_) in enumerate(HID):
    for i,(ix,iy,_,_) in enumerate(IN):
        o.append(line(ix+30,iy,hx-32,hy,"#9aa3b2",1.6,"ta"))
for (i,j),(x,y) in {(0,0):(200,83),(1,0):(255,118),(0,1):(255,172),(1,1):(200,212)}.items():
    o.append(halo(x,y,f"{W1[j][i]:g}",11,BLUE))
for j,(hx,hy,_,_,_) in enumerate(HID):
    o.append(line(hx+32,hy,OUT[0]-34,OUT[1],"#9aa3b2",1.6,"ta"))
o.append(halo(450,104,"1.2",11,BLUE));o.append(halo(450,203,"−0.8",11,BLUE))
for ix,iy,n,v in IN:
    o.append(circ(ix,iy,30,LBL));o.append(T(ix,iy-3,n,10,BLUE,"middle","700"));o.append(T(ix,iy+12,v,10.5,BLUE,"middle"))
for j,(hx,hy,n,v,zt) in enumerate(HID):
    o.append(circ(hx,hy,32,"#ecfdf5",TEAL));o.append(T(hx,hy-4,f"{n} = {v}",11,TEAL,"middle","800"));o.append(T(hx,hy+12,"ReLU",9.5,TEAL,"middle"))
    o.append(T(hx,hy+(48 if j==1 else -42),f"{zt}, bias {b1[j]:g}",9.5,MUT,"middle","700"))
o.append(circ(OUT[0],OUT[1],34,"#fff7e6",ORANGE));o.append(T(OUT[0],OUT[1]-4,"p = 0.96",11,"#9a5b00","middle","800"));o.append(T(OUT[0],OUT[1]+12,"sigmoid",9.5,"#9a5b00","middle"))
o.append(T(OUT[0],OUT[1]+52,"z = 3.2, bias −1",9.5,MUT,"middle","700"))
for x,t in ((90,"input layer"),(330,"hidden layer"),(560,"output layer")):
    o.append(T(x,282,t,11,INK,"middle","800"))
R['NET']="\n    ".join(o)
# ---------- BACKPROP ----------
o=[f'<defs>{ARR("fa",BLUE)}{ARR("ba",ORA)}</defs>']
x,y=2.0,1;w1,b1_,w2,b2=0.5,-0.5,2.0,-1.0
z1=w1*x+b1_;h=sg(z1);z2=w2*h+b2;p=sg(z2);L=-math.log(p)
d2=p-y;dh=d2*w2;d1=dh*h*(1-h)
nodes=[("x","2.0",None),("z1",f"{z1:.2f}",f"{d1:.3f}"),("h",f"{h:.3f}",f"{dh:.3f}"),("z2",f"{z2:.3f}",f"{d2:.3f}"),("p",f"{p:.3f}",None),("L",f"{L:.3f}",None)]
xs=[40,160,280,400,520,640];bw=52
ops=["× w1 + b1","σ","× w2 + b2","σ","−ln p"]
bops=["× x","× h(1−h)","× w2","",""]
o.append(T(14,30,"Forward pass: values, left to right",11.5,BLUE,"start","800"))
for i,(n,v,g) in enumerate(nodes):
    X=xs[i]
    o.append(rbox(X-bw/2,78,bw,52,"#ffffff",INK,12))
    o.append(T(X,109,n,13,INK,"middle","800"))
    o.append(T(X,66,v,11,BLUE,"middle","700"))
    if g is not None: o.append(T(X,152,f"dL/d{n} = {g}",10,ORA,"middle","700"))
for i in range(5):
    a_,b_=xs[i]+bw/2,xs[i+1]-bw/2
    o.append(line(a_+3,92,b_-3,92,BLUE,1.8,"fa"));o.append(T((a_+b_)/2,86,ops[i],9.5,BLUE,"middle","700"))
    o.append(line(b_-3,116,a_+3,116,ORA,1.8,"ba"))
    if bops[i]: o.append(T((a_+b_)/2,130,bops[i],9.5,ORA,"middle","700"))
o.append(T(xs[4],152,"p − y covers",9.5,ORA,"middle","700"));o.append(T(xs[4],164,"both links",9.5,ORA,"middle","700"))
o.append(T(xs[5],152,"start here",10,ORA,"middle","700"))
o.append(T(xs[1],170,f"→ dL/dw1 = {d1*x:.3f}",9.5,ORA,"middle"))
o.append(T(xs[3],170,f"→ dL/dw2 = {d2*h:.3f}",9.5,ORA,"middle"))
o.append(T(14,204,"Backward pass: slopes of the loss, right to left (each = slope on its right × local slope)",11.5,ORA,"start","800"))
R['BACKPROP']="\n    ".join(o)
# ---------- BOUND ----------
D=ring_data();net,hist=train_net(D);lg=train_logreg(D)
acc=lambda fn:sum((fn(*xx)>0.5)==yy for xx,yy in D)/len(D)
an,al=acc(net),acc(lg)
assert an==1.0 and round(al*100)==69,(an,al)
o=[]
for k,(fn,title,col,a) in enumerate(((lg,"Logistic regression (1 neuron)",APPLE,al),(net,"Network: 8 hidden neurons",TEAL,an))):
    ox=55+k*330;oy=30;W=H=210
    P=axes(o,ox,oy,W,H,(-1.2,1.2),(-1.2,1.2),[-1,0,1],[-1,0,1],"x1","x2" if k==0 else None,"{:.0f}","{:.0f}")
    n=42;c=W/n
    for i in range(n):
        for j in range(n):
            u=-1.2+(i+0.5)/n*2.4;v=1.2-(j+0.5)/n*2.4;pp=fn(u,v)
            colr=ORA if pp>0.5 else BLUE;op=0.08+0.32*abs(pp-0.5)*2
            o.append(f'<rect x="{f(ox+i*c)}" y="{f(oy+j*c)}" width="{f(c+0.3)}" height="{f(c+0.3)}" fill="{colr}" fill-opacity="{op:.2f}"/>')
    for (u,v),l in D:
        x,y=P(u,v)
        if l: o.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="3.3" fill="{ORA}" stroke="#fff" stroke-width="0.8"/>')
        else: o.append(f'<rect x="{f(x-3)}" y="{f(y-3)}" width="6" height="6" fill="{BLUE}" stroke="#fff" stroke-width="0.8"/>')
    o.append(f'<rect x="{ox}" y="{oy}" width="{W}" height="{H}" fill="none" stroke="{INK}" stroke-width="1.2"/>')
    o.append(T(ox+W/2,oy-10,title,12,col,"middle","800"))
    o.append(T(ox+W+12,oy+30,f"accuracy",10.5,MUT,"start","700"));o.append(T(ox+W+12,oy+48,f"{round(a*100)}%",16,col,"start","800"))
o.append(f'<rect x="272" y="270" width="8" height="8" fill="{BLUE}"/>');o.append(T(285,278,"class A",10,INK))
o.append(f'<circle cx="352" cy="274" r="4" fill="{ORA}"/>');o.append(T(361,278,"class B",10,INK))
R['BOUND']="\n    ".join(o)
# ---------- RELU ----------
o=[]
tgt=lambda t:math.sin(2*math.pi*t)
for k,n in enumerate((4,12)):
    ox=55+k*330;oy=30;W=260;H=160
    uid=f"rl{k}"
    o.append(f'<clipPath id="{uid}"><rect x="{ox}" y="{oy}" width="{W}" height="{H}"/></clipPath>')
    P=axes(o,ox,oy,W,H,(0,1),(-1.4,1.4),[0,.25,.5,.75,1],[-1,0,1],"x","y" if k==0 else None,"{:g}","{:.0f}")
    o.append(T(ox+W/2,oy-10,f"{n} ReLU neurons",12.5,TEAL,"middle","800"))
    o.append('<path d="M'+" L".join(f"{f(P(t/200,tgt(t/200))[0])},{f(P(t/200,tgt(t/200))[1])}" for t in range(201))+f'" fill="none" stroke="#9fb6f7" stroke-width="2" stroke-dasharray="5 3"/>')
    knots=[i/n for i in range(n+1)]
    # build as sum of ReLUs and evaluate (check equals interpolation)
    sl=[(tgt(knots[i+1])-tgt(knots[i]))*n for i in range(n)]
    def g(t):
        v=tgt(0)+sl[0]*t
        for i in range(1,n): v+=(sl[i]-sl[i-1])*max(0,t-knots[i])
        return v
    assert all(abs(g(kk)-tgt(kk))<1e-9 for kk in knots)
    o.append(f'<path clip-path="url(#{uid})" d="M'+" L".join(f"{f(P(t/400,g(t/400))[0])},{f(P(t/400,g(t/400))[1])}" for t in range(401))+f'" fill="none" stroke="{TEAL}" stroke-width="2.4"/>')
    for kk in knots[1:-1]:
        x,y=P(kk,g(kk));o.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="3.2" fill="{ORA}"/>')
o.append(line(220,236,242,236,"#9fb6f7",2,dash="5 3"));o.append(T(248,240,"target wave",10,INK))
o.append(line(340,236,362,236,TEAL,2.4));o.append(T(368,240,"network",10,INK))
o.append(f'<circle cx="440" cy="236" r="3.2" fill="{ORA}"/>');o.append(T(448,240,"bends",10,INK))
R['RELU']="\n    ".join(o)
# ---------- COVER ----------
o=[]
layers=[3,5,5,2];X=[60,160,260,360]
pos=[[(X[i],130+(j-(n-1)/2)*42) for j in range(n)] for i,n in enumerate(layers)]
for i in range(3):
    for a in pos[i]:
        for b in pos[i+1]:
            o.append(f'<line x1="{f(a[0])}" y1="{f(a[1])}" x2="{f(b[0])}" y2="{f(b[1])}" stroke="#ffffff" stroke-opacity="0.35" stroke-width="1.5"/>')
for i,L_ in enumerate(pos):
    for (x_,y_) in L_:
        col="#fb923c" if i in (0,3) else "#ffffff"
        o.append(f'<circle cx="{f(x_)}" cy="{f(y_)}" r="13" fill="{col}"/>')
R['COVERART']="\n    ".join(o)
# ---------- CODE ----------
d=os.path.dirname(os.path.abspath(out));fp=os.path.join(d,'xor_network.py')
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
open(out,'w').write(s);print('ok',an,al,hist[-1])
