import math,sys,random
src,out=sys.argv[1],sys.argv[2]
s=open(src).read()
f=lambda v:f"{v:.1f}"
R={}
INK="#1b2333";MUT="#5b6577";BLUE="#1e3a8a";TEAL="#0f766e";ORA="#ea580c"
APPLE="#c62828";ORANGE="#f59e0b";BG="#f6f8fb"
F=[(1.5,.20,'A'),(1.38,.31,'A'),(2.1,.47,'A'),(1.7,.55,'A'),(1.45,.62,'A'),
   (2.0,.90,'O'),(1.6,.85,'O'),(2.05,.88,'O'),(2.3,.45,'O'),(2.2,.70,'O')]
def T(x,y,t,size=10.5,fill=INK,anchor="start",weight=None,extra=""):
    w=f' font-weight="{weight}"' if weight else ''
    return f'<text x="{f(x)}" y="{f(y)}" font-size="{size}" fill="{fill}" text-anchor="{anchor}"{w}{extra}>{t}</text>'
def axes(o,ox,oy,W,H,xr,yr,xt,yt,xl,yl,xfmt="{:.1f}",yfmt="{:.1f}"):
    o.append(f'<rect x="{ox}" y="{oy}" width="{W}" height="{H}" fill="{BG}" stroke="{INK}" stroke-width="1.2"/>')
    P=lambda x,y:(ox+(x-xr[0])/(xr[1]-xr[0])*W, oy+H-(y-yr[0])/(yr[1]-yr[0])*H)
    for v in xt:
        x,_=P(v,yr[0]);o.append(T(x,oy+H+13,xfmt.format(v),9.5,MUT,"middle"))
    for v in yt:
        _,y=P(xr[0],v);o.append(T(ox-5,y+3.5,yfmt.format(v),9.5,MUT,"end"))
    o.append(T(ox+W/2,oy+H+28,xl,10.5,INK,"middle"))
    o.append(T(ox-32,oy+H/2,yl,10.5,INK,"middle",extra=f' transform="rotate(-90 {f(ox-32)} {f(oy+H/2)})"'))
    return P
def fruit(o,x,y,l,r=6.5):
    if l=='A': o.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="{r}" fill="{APPLE}" stroke="#fff" stroke-width="1.5"/>')
    else: o.append(f'<rect x="{f(x-r)}" y="{f(y-r)}" width="{2*r}" height="{2*r}" rx="2" fill="{ORANGE}" stroke="#fff" stroke-width="1.5"/>')
def star(x,y,r=9,col=BLUE):
    pts=[]
    for k in range(10):
        a=-math.pi/2+k*math.pi/5;rr=r if k%2==0 else r*0.45
        pts.append(f"{f(x+rr*math.cos(a))},{f(y+rr*math.sin(a))}")
    return f'<polygon points="{" ".join(pts)}" fill="{col}" stroke="#fff" stroke-width="1.2"/>'
def legend(o,x,y):
    fruit(o,x,y,'A',5.5);o.append(T(x+10,y+4,"apple",10,INK))
    fruit(o,x+62,y,'O',5.5);o.append(T(x+72,y+4,"orange",10,INK))
# ---------- KNN ----------
o=[]
ox,oy,W,H=70,20,420,240
xr=(1.2,2.45);yr=(0.0,1.0)
P=axes(o,ox,oy,W,H,xr,yr,[1.2,1.4,1.6,1.8,2.0,2.2,2.4],[0,.2,.4,.6,.8,1.0],"weight (× 100 g)","colour (0 = green, 1 = orange)")
sx=W/(xr[1]-xr[0]);sy=H/(yr[1]-yr[0])
q=(1.85,0.70);qx,qy=P(*q)
for rad,col,lab in ((0.215,TEAL,"k = 1"),(0.272,BLUE,"k = 3")):
    o.append(f'<ellipse cx="{f(qx)}" cy="{f(qy)}" rx="{f(rad*sx)}" ry="{f(rad*sy)}" fill="{col}" fill-opacity="0.06" stroke="{col}" stroke-width="1.6" stroke-dasharray="5 3"/>')
for i,(a,c,l) in enumerate(F):
    x,y=P(a,c);fruit(o,x,y,l)
    o.append(T(x+9,y-7,f"#{i+1}",9,MUT))
o.append(star(qx,qy))
o.append(T(qx+13,qy+4,"new fruit (1.85, 0.70)",10,BLUE,"start","700"))
lx=ox+W+22
legend(o,lx,40)
o.append(star(lx,64,7));o.append(T(lx+10,68,"new fruit",10,INK))
o.append(f'<line x1="{lx-6}" y1="88" x2="{lx+6}" y2="88" stroke="{TEAL}" stroke-width="1.8" stroke-dasharray="4 2"/>')
o.append(T(lx+10,92,"k = 1 → apple",10,TEAL,weight="700"))
o.append(f'<line x1="{lx-6}" y1="108" x2="{lx+6}" y2="108" stroke="{BLUE}" stroke-width="1.8" stroke-dasharray="4 2"/>')
o.append(T(lx+10,112,"k = 3 → orange",10,BLUE,weight="700"))
o.append(T(lx-6,140,"Nearest:",10,INK,weight="700"))
for j,t in enumerate(["#4 apple · 0.21","#6 orange · 0.25","#8 orange · 0.27","#7 orange · 0.29","#3 apple · 0.34"]):
    o.append(T(lx-6,157+j*15,t,9.8,MUT))
R['KNN']="\n    ".join(o)
# ---------- TREE ----------
o=[]
def box(o,x,y,w,h,txt,fill="#eef2ff",stroke=BLUE,col=BLUE,size=11,weight="700"):
    o.append(f'<rect x="{f(x-w/2)}" y="{f(y-h/2)}" width="{w}" height="{h}" rx="8" fill="{fill}" stroke="{stroke}" stroke-width="1.5"/>')
    lines=txt.split("|")
    for k,t in enumerate(lines):
        o.append(T(x,y+4+(k-(len(lines)-1)/2)*13,t,size,col,"middle",weight))
def edge(o,x1,y1,x2,y2,lab,lx,ly):
    o.append(f'<line x1="{f(x1)}" y1="{f(y1)}" x2="{f(x2)}" y2="{f(y2)}" stroke="{MUT}" stroke-width="1.5"/>')
    o.append(T(lx,ly,lab,9.8,MUT,"middle","700"))
box(o,160,45,170,40,"colour &lt; 0.66 ?|10 fruits · Gini 0.50",size=10.5)
box(o,85,145,150,40,"weight &lt; 2.2 ?|5 apples + 1 orange",size=10.5)
box(o,262,145,104,40,"ORANGE|4 oranges",fill="#fff7e6",stroke=ORANGE,col="#9a5b00",size=10.5)
box(o,40,245,80,40,"APPLE|5 apples",fill="#fdecec",stroke=APPLE,col=APPLE,size=10.5)
box(o,150,245,96,40,"ORANGE|1 orange (#9)",fill="#fff7e6",stroke=ORANGE,col="#9a5b00",size=10)
edge(o,130,65,95,125,"yes",100,96);edge(o,190,65,250,125,"no",232,96)
edge(o,70,165,48,225,"yes",48,198);edge(o,100,165,140,225,"no",134,198)
ox,oy,W,H=390,20,260,240
xr=(1.2,2.45);yr=(0.0,1.0)
P=axes(o,ox,oy,W,H,xr,yr,[1.2,1.6,2.0,2.4],[0,.2,.4,.6,.8,1.0],"weight (× 100 g)","colour")
x0,y0=P(1.2,0);x1,yc=P(2.45,0.66);xw,_=P(2.2,0);_,y1=P(0,1)
o.append(f'<rect x="{f(x0)}" y="{f(y1)}" width="{f(x1-x0)}" height="{f(yc-y1)}" fill="{ORANGE}" fill-opacity="0.18"/>')
o.append(f'<rect x="{f(x0)}" y="{f(yc)}" width="{f(xw-x0)}" height="{f(y0-yc)}" fill="{APPLE}" fill-opacity="0.12"/>')
o.append(f'<rect x="{f(xw)}" y="{f(yc)}" width="{f(x1-xw)}" height="{f(y0-yc)}" fill="{ORANGE}" fill-opacity="0.18"/>')
o.append(f'<line x1="{f(x0)}" y1="{f(yc)}" x2="{f(x1)}" y2="{f(yc)}" stroke="{BLUE}" stroke-width="2"/>')
o.append(f'<line x1="{f(xw)}" y1="{f(yc)}" x2="{f(xw)}" y2="{f(y0)}" stroke="{BLUE}" stroke-width="2"/>')
o.append(T(x0+6,yc-5,"colour = 0.66",9.5,BLUE,weight="700"))
o.append(T(xw-4,y0-8,"weight = 2.2",9.5,BLUE,"end","700"))
for a,c,l in F:
    x,y=P(a,c);fruit(o,x,y,l,6)
R['TREE']="\n    ".join(o)
# ---------- FOREST ----------
o=[]
o.append('<path d="M60,95 L60,18 L532,18" fill="none" stroke="#c9d3e3" stroke-width="1.3"/>')
o.append(f'<rect x="10" y="95" width="100" height="56" rx="10" fill="#eef2ff" stroke="{BLUE}" stroke-width="1.5"/>')
o.append(T(60,118,"new fruit",11,BLUE,"middle","700"));o.append(T(60,135,"(1.85, 0.70)",10,BLUE,"middle"))
votes=["orange","orange","apple","orange","orange"]
for k,v in enumerate(votes):
    cx=180+k*88;cy=60
    o.append(f'<line x1="{cx}" y1="18" x2="{cx}" y2="{cy-22}" stroke="#c9d3e3" stroke-width="1.3"/>')
    # small tree
    nodes=[(cx,cy-22),(cx-16,cy+2),(cx+16,cy+2),(cx-26,cy+26),(cx-6,cy+26),(cx+8,cy+26),(cx+24,cy+26)]
    for a,b in ((0,1),(0,2),(1,3),(1,4),(2,5),(2,6)):
        o.append(f'<line x1="{nodes[a][0]}" y1="{nodes[a][1]}" x2="{nodes[b][0]}" y2="{nodes[b][1]}" stroke="{TEAL}" stroke-width="1.6"/>')
    for j,(x,y) in enumerate(nodes):
        col=TEAL if j<3 else ([APPLE,ORANGE,ORANGE,APPLE,ORANGE,APPLE,ORANGE,ORANGE,APPLE,ORANGE,ORANGE,APPLE,ORANGE,APPLE,APPLE,ORANGE,ORANGE,ORANGE,APPLE,ORANGE][(k*4+j-3)%20])
        o.append(f'<circle cx="{x}" cy="{y}" r="5.5" fill="{col}"/>')
    o.append(T(cx,cy+52,f"tree {k+1}",10,MUT,"middle"))
    vcol=APPLE if v=="apple" else "#9a5b00"
    o.append(f'<rect x="{cx-34}" y="{cy+64}" width="68" height="24" rx="12" fill="{"#fdecec" if v=="apple" else "#fff7e6"}" stroke="{APPLE if v=="apple" else ORANGE}" stroke-width="1.3"/>')
    o.append(T(cx,cy+80,v,10.5,vcol,"middle","700"))
    o.append(f'<line x1="{cx}" y1="{cy+88}" x2="{356}" y2="{190}" stroke="#c9d3e3" stroke-width="1.3"/>')
o.append(f'<rect x="250" y="190" width="212" height="44" rx="10" fill="#ecfdf5" stroke="{TEAL}" stroke-width="1.6"/>')
o.append(T(356,209,"majority vote: 4 orange vs 1 apple",11,TEAL,"middle","700"))
o.append(T(356,226,"→ forest says ORANGE",11,TEAL,"middle","700"))
R['FOREST']="\n    ".join(x for x in o if x)
# ---------- KMEANS ----------
Pts=[(1,1),(1.5,2),(3,4),(5,7),(3.5,5),(4.5,5),(3.5,4.5)]
def km_panel(o,ox,title,cents,groups):
    oy,W,H=36,250,200
    o.append(T(ox+W/2,oy-12,title,12,BLUE,"middle","800"))
    P=axes(o,ox,oy,W,H,(0,6),(0,8),[0,1,2,3,4,5,6],[0,2,4,6,8],"visits per month","basket (× 10 €)","{:.0f}","{:.0f}")
    cols=[TEAL,ORA]
    for (x,y),g in zip(Pts,groups):
        cx,cy=P(*cents[g]);px,py=P(x,y)
        o.append(f'<line x1="{f(px)}" y1="{f(py)}" x2="{f(cx)}" y2="{f(cy)}" stroke="{cols[g]}" stroke-opacity="0.45" stroke-width="1.2" stroke-dasharray="3 2"/>')
    for i,((x,y),g) in enumerate(zip(Pts,groups)):
        px,py=P(x,y)
        o.append(f'<circle cx="{f(px)}" cy="{f(py)}" r="6" fill="{cols[g]}" stroke="#fff" stroke-width="1.4"/>')
        dx,dy={0:(9,4),1:(9,4),2:(-9,4),3:(-9,4),4:(-9,-6),5:(9,4),6:(9,10)}[i]
        o.append(T(px+dx,py+dy,f"P{i+1}",9.5,MUT,"start" if dx>0 else "end","700"))
    for k,c in enumerate(cents):
        cx,cy=P(*c)
        o.append(f'<path d="M{f(cx-7)},{f(cy-7)} L{f(cx+7)},{f(cy+7)} M{f(cx-7)},{f(cy+7)} L{f(cx+7)},{f(cy-7)}" stroke="#fff" stroke-width="5"/>')
        o.append(f'<path d="M{f(cx-7)},{f(cy-7)} L{f(cx+7)},{f(cy+7)} M{f(cx-7)},{f(cy+7)} L{f(cx+7)},{f(cy-7)}" stroke="{cols[k]}" stroke-width="2.6"/>')
    return P
o=[]
g1=[0,0,1,1,1,1,1]
P=km_panel(o,60,"Step 1: start at P1 and P6, assign",[(1,1),(4.5,5)],g1)
P=km_panel(o,400,"Step 2: move centroids, assign again",[(1.25,1.5),(3.9,5.1)],g1)
x,y=P(1.25,1.5);o.append(T(x+12,y+18,"C1 (1.25, 1.5)",9.5,TEAL,weight="700"))
x,y=P(3.9,5.1);o.append(T(x,y-18,"C2 (3.9, 5.1)",9.5,ORA,"middle","700"))
o.append(f'<path d="M318,140 L360,140" stroke="{MUT}" stroke-width="2" marker-end="url(#kmarr)"/>')
o.insert(0,f'<defs><marker id="kmarr" markerWidth="8" markerHeight="8" refX="6" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 Z" fill="{MUT}"/></marker></defs>')
R['KMEANS']="\n    ".join(o)
# ---------- REG ----------
xs=[0.05,0.18,0.3,0.42,0.55,0.68,0.8,0.93]
nz=[0.15,-0.2,0.1,-0.15,0.2,-0.1,0.15,-0.12]
ys=[math.sin(2*math.pi*x)+e for x,e in zip(xs,nz)]
def solve(A,b):
    n=len(b);M=[row[:]+[b[i]] for i,row in enumerate(A)]
    for c in range(n):
        p=max(range(c,n),key=lambda r:abs(M[r][c]));M[c],M[p]=M[p],M[c]
        for r in range(n):
            if r!=c:
                fac=M[r][c]/M[c][c]
                for k in range(c,n+1): M[r][k]-=fac*M[c][k]
    return [M[i][n]/M[i][i] for i in range(n)]
D=8
def phi(x): u=2*x-1; return [u**j for j in range(D)]
def fit(lam):
    X=[phi(x) for x in xs]
    A=[[sum(X[r][i]*X[r][j] for r in range(8))+(lam if i==j and i>0 else 0) for j in range(D)] for i in range(D)]
    b=[sum(X[r][i]*ys[r] for r in range(8)) for i in range(D)]
    return solve(A,b)
def pred(w,x): return sum(a*b for a,b in zip(w,phi(x)))
w0=fit(1e-12);w1=fit(1e-3)
assert max(abs(pred(w0,x)-y) for x,y in zip(xs,ys))<1e-4
wmax0=max(abs(v) for v in w0);wmax1=max(abs(v) for v in w1)
o=[]
for k,(w,title,col,wm) in enumerate(((w0,"No regularisation (λ = 0)",ORA,wmax0),(w1,"Small L2 penalty (λ = 0.001)",TEAL,wmax1))):
    ox=55+k*335;oy=30;W=270;H=170
    uid=f"rg{k}"
    o.append(f'<clipPath id="{uid}"><rect x="{ox}" y="{oy}" width="{W}" height="{H}"/></clipPath>')
    P=axes(o,ox,oy,W,H,(0,1),(-2,2),[0,.25,.5,.75,1],[-2,-1,0,1,2],"x","y","{:.2f}","{:.0f}")
    o[-1]=T(ox-28,oy+H/2,"y",10.5,INK,"middle",extra=f' transform="rotate(-90 {ox-28} {oy+H/2})"')
    o.append(T(ox+W/2,oy-10,title,12,col,"middle","800"))
    q=[P(t/300,pred(w,t/300)) for t in range(301)]
    tq=[P(t/300,math.sin(2*math.pi*t/300)) for t in range(301)]
    o.append(f'<path clip-path="url(#{uid})" d="M'+" L".join(f"{f(x)},{f(y)}" for x,y in tq)+f'" fill="none" stroke="#9fb6f7" stroke-width="1.5" stroke-dasharray="5 3"/>')
    o.append(f'<path clip-path="url(#{uid})" d="M'+" L".join(f"{f(x)},{f(y)}" for x,y in q)+f'" fill="none" stroke="{col}" stroke-width="2.4"/>')
    for x,y in zip(xs,ys):
        px,py=P(x,y);o.append(f'<circle cx="{f(px)}" cy="{f(py)}" r="4.5" fill="{BLUE}" stroke="#fff" stroke-width="1.2"/>')
    o.append(T(ox+6,oy+H-8,f"largest weight ≈ {wm:,.0f}" if wm>=10 else f"largest weight ≈ {wm:.1f}",10,col,"start","700"))
o.append(f'<line x1="250" y1="238" x2="270" y2="238" stroke="#9fb6f7" stroke-width="1.5" stroke-dasharray="5 3"/>')
o.append(T(276,242,"true pattern",10,MUT))
o.append(f'<circle cx="370" cy="238" r="4.5" fill="{BLUE}"/>');o.append(T(379,242,"training points",10,MUT))
R['REG']="\n    ".join(o)
REGW=(wmax0,wmax1)
# ---------- CV ----------
o=[]
sc=[0.90,0.85,0.95,0.80,0.90]
o.append(T(150,22,"the whole training data, split into 5 folds",10.5,MUT,"start"))
for r in range(5):
    y=34+r*38
    o.append(T(60,y+20,f"Round {r+1}",11,INK,"end","700"))
    for c in range(5):
        x=75+c*86;val=(c==r)
        o.append(f'<rect x="{x}" y="{y}" width="82" height="28" rx="5" fill="{"#fed7aa" if val else "#dbe4fb"}" stroke="{ORA if val else "#6b8be0"}" stroke-width="1.3"/>')
        o.append(T(x+41,y+18,"validate" if val else "train",10,"#9a3412" if val else BLUE,"middle","700" if val else None))
    o.append(T(520,y+19,f"accuracy {sc[r]:.2f}",11,INK,"start","700"))
o.append(f'<line x1="515" y1="226" x2="625" y2="226" stroke="{INK}" stroke-width="1"/>')
o.append(T(520,243,"mean 0.88",12,TEAL,"start","800"))
R['CV']="\n    ".join(o)
# ---------- TUNE ----------
tr=[0.72,0.80,0.86,0.91,0.94,0.97,0.985,0.995,1.0,1.0]
cv=[0.70,0.78,0.84,0.87,0.85,0.83,0.81,0.795,0.785,0.775]
o=[]
ox,oy,W,H=70,20,420,200
P=axes(o,ox,oy,W,H,(0.5,10.5),(0.6,1.02),list(range(1,11)),[0.6,0.7,0.8,0.9,1.0],"maximum tree depth","accuracy","{:.0f}","{:.1f}")
xb,_=P(4,0);_,yt=P(0,1.02);_,yb=P(0,0.6)
o.append(f'<line x1="{f(xb)}" y1="{f(yt)}" x2="{f(xb)}" y2="{f(yb)}" stroke="{TEAL}" stroke-width="1.5" stroke-dasharray="5 3"/>')
xl,_=P(1.4,0);xr2,_=P(8.6,0)
o.append(T(xl,yb-10,"underfit",10.5,MUT,"middle","700"))
o.append(T(xr2,yb-10,"overfit",10.5,MUT,"middle","700"))
for data,col in ((tr,BLUE),(cv,ORA)):
    q=[P(i+1,v) for i,v in enumerate(data)]
    o.append('<path d="M'+" L".join(f"{f(x)},{f(y)}" for x,y in q)+f'" fill="none" stroke="{col}" stroke-width="2.4"/>')
    for x,y in q: o.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="3.6" fill="{col}"/>')
x,y=P(4,0.66);o.append(T(x+6,y,"best: depth 4",10.5,TEAL,"start","800"))
lx=ox+W+18
o.append(f'<line x1="{lx}" y1="60" x2="{lx+20}" y2="60" stroke="{BLUE}" stroke-width="2.4"/>');o.append(T(lx+26,64,"training",10.5,INK))
o.append(f'<line x1="{lx}" y1="82" x2="{lx+20}" y2="82" stroke="{ORA}" stroke-width="2.4"/>');o.append(T(lx+26,86,"cross-validation",10.5,INK))
R['TUNE']="\n    ".join(o)
# ---------- FLOW ----------
o=['<defs><marker id="flarr" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 Z" fill="#5b6577"/></marker></defs>']
def arrow(o,x1,y1,x2,y2,lab=None,lx=None,ly=None):
    o.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{MUT}" stroke-width="1.5" marker-end="url(#flarr)"/>')
    if lab: o.append(T(lx,ly,lab,9.8,MUT,"middle","700"))
def q_(o,x,y,w,txt): box(o,x,y,w,44,txt,fill="#eef2ff",stroke=BLUE,col=BLUE,size=10.5)
def a_(o,x,y,w,txt): box(o,x,y,w,44,txt,fill="#ecfdf5",stroke=TEAL,col=TEAL,size=10.2)
q_(o,110,40,170,"Do you have labels?")
a_(o,110,140,170,"Unsupervised:|k-means clustering")
arrow(o,110,62,110,116,"no",124,92)
q_(o,350,40,190,"What kind of data?")
arrow(o,195,40,253,40,"yes",224,33)
a_(o,560,40,170,"Neural networks|(Modules 7 to 10)")
arrow(o,445,40,473,40)
o.append(T(560,78,"for images, text, sound",9.8,MUT,"middle","700"))
o.append(f'<path d="M445,40 L460,40 L460,60" fill="none" stroke="none"/>')
q_(o,350,150,190,"Must you explain|each decision?")
arrow(o,350,62,350,126,"table",374,96)
a_(o,200,245,200,"Logistic regression|or a small tree")
a_(o,500,245,200,"Random forest or|gradient boosting")
arrow(o,300,172,250,221,"yes",262,192)
arrow(o,400,172,450,221,"no",438,192)
o.append(T(560,140,"Always start with a",9.8,MUT,"middle"))
o.append(T(560,154,"simple baseline, then",9.8,MUT,"middle"))
o.append(T(560,168,"compare with CV.",9.8,MUT,"middle"))
R['FLOW']="\n    ".join(o)
# ---------- COVER ----------
o=[]
rnd=random.Random(5)
cl=[((110,90),"#fb923c"),((290,80),"#ffffff"),((200,190),"#9fb6f7")]
for (cx,cy),col in cl:
    for _ in range(14):
        a=rnd.uniform(0,2*math.pi);r=abs(rnd.gauss(0,28))
        o.append(f'<circle cx="{f(cx+r*math.cos(a))}" cy="{f(cy+r*0.8*math.sin(a))}" r="5" fill="{col}" fill-opacity="0.85"/>')
    o.append(f'<path d="M{cx-9},{cy-9} L{cx+9},{cy+9} M{cx-9},{cy+9} L{cx+9},{cy-9}" stroke="#ffffff" stroke-width="3.5"/>')
o.append('<path d="M200,0 L200,135 M0,135 L400,135" stroke="#ffffff" stroke-opacity="0.35" stroke-width="2" stroke-dasharray="6 5"/>')
R['COVERART']="\n    ".join(o)
for k,v in R.items():
    assert '{{'+k+'}}' in s,k; s=s.replace('{{'+k+'}}',v)
assert '{{' not in s
open(out,'w').write(s);print('ok',REGW)
