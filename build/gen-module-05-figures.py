import math,sys,random
src,out=sys.argv[1],sys.argv[2]
s=open(src).read()
f=lambda v:f"{v:.1f}"
R={}
X=[1.0,1.5,2.0,2.5,3.0];Y=[35,50,62,80,93]
def mse(w,b,xs=X): return sum((w*x+b-y)**2 for x,y in zip(xs,Y))/5
def grad(w,b,idx=range(5),xs=X):
    idx=list(idx);n=len(idx)
    e=[(w*xs[i]+b-Y[i],xs[i]) for i in idx]
    return 2/n*sum(a*x for a,x in e),2/n*sum(a for a,x in e)
def eig2(M):
    a,b,c=M[0][0],M[0][1],M[1][1]
    tr=a+c;dt=a*c-b*b;l1=tr/2+math.sqrt(tr*tr/4-dt);l2=tr/2-math.sqrt(tr*tr/4-dt)
    if abs(b)>1e-12: v1=(l1-c,b)
    else: v1=(1,0) if a>=c else (0,1)
    n=math.hypot(*v1);v1=(v1[0]/n,v1[1]/n);v2=(-v1[1],v1[0])
    if abs(b)<1e-12 and a<c: l1,l2=l2,l1
    return (l1,v1),(l2,v2)
def ellipse(M,cw,cb,c,P):
    (l1,v1),(l2,v2)=eig2(M);pts=[]
    for k in range(73):
        t=2*math.pi*k/72;u=math.sqrt(c/l1)*math.cos(t);v=math.sqrt(c/l2)*math.sin(t)
        pts.append(P(cw+u*v1[0]+v*v2[0],cb+u*v1[1]+v*v2[1]))
    return "M"+" L".join(f"{f(x)},{f(y)}" for x,y in pts)+" Z"
uid=[0]
def landscape(ox,oy,W,H,wr,br,M,cw,cb,paths,title=None,blabel="b",levels=(1,3,8,20,45,90,160,260)):
    uid[0]+=1;cid=f"clip{uid[0]}"
    P=lambda w,b:(ox+(w-wr[0])/(wr[1]-wr[0])*W, oy+H-(b-br[0])/(br[1]-br[0])*H)
    o=[f'<clipPath id="{cid}"><rect x="{ox}" y="{oy}" width="{W}" height="{H}"/></clipPath>',
       f'<rect x="{ox}" y="{oy}" width="{W}" height="{H}" fill="#f6f8fb" stroke="#1b2333" stroke-width="1.2"/>',f'<g clip-path="url(#{cid})">']
    for i,L in enumerate(levels):
        sh=int(225-i*12)
        o.append(f'<path d="{ellipse(M,cw,cb,L,P)}" fill="none" stroke="#9fb6f7" stroke-width="1.1"/>')
    for pts,col,wd in paths:
        q=[P(w,b) for w,b in pts]
        o.append(f'<path d="M'+" L".join(f"{f(x)},{f(y)}" for x,y in q)+f'" fill="none" stroke="{col}" stroke-width="{wd}" stroke-linejoin="round"/>')
        o.append(f'<circle cx="{f(q[0][0])}" cy="{f(q[0][1])}" r="4.5" fill="{col}"/>')
    x,y=P(cw,cb);o.append(f'<path d="M{f(x-6)},{f(y)} L{f(x+6)},{f(y)} M{f(x)},{f(y-6)} L{f(x)},{f(y+6)}" stroke="#0f766e" stroke-width="2.5"/>')
    o.append('</g>')
    for v in range(int(math.ceil(wr[0]/5))*5,int(wr[1])+1,5):
        x,_=P(v,br[0]);o.append(f'<text x="{f(x)}" y="{oy+H+13}" font-size="9.5" fill="#5b6577" text-anchor="middle">{v}</text>')
    step=10
    for v in range(int(math.ceil(br[0]/step))*step,int(br[1])+1,step):
        _,y=P(wr[0],v);o.append(f'<text x="{ox-5}" y="{f(y+3.5)}" font-size="9.5" fill="#5b6577" text-anchor="end">{v}</text>')
    o.append(f'<text x="{ox+W/2}" y="{oy+H+27}" font-size="10.5" fill="#1b2333" text-anchor="middle">w (slope)</text>')
    o.append(f'<text x="{ox-28}" y="{oy+H/2}" font-size="10.5" fill="#1b2333" text-anchor="middle" transform="rotate(-90 {ox-28} {oy+H/2})">{blabel}</text>')
    if title: o.append(f'<text x="{ox+W/2}" y="{oy-8}" font-size="12.5" font-weight="800" fill="#1e3a8a" text-anchor="middle">{title}</text>')
    return o
Mraw=[[4.5,2],[2,1]]
def run(lr,n,start=(20,20),beta=0,batch=None,xs=X,seed=1):
    w,b=start;vw=vb=0;pts=[(w,b)];rnd=random.Random(seed)
    for t in range(n):
        idx=[rnd.randrange(5)] if batch==1 else range(5)
        gw,gb=grad(w,b,idx,xs);vw=beta*vw+gw;vb=beta*vb+gb;w-=lr*vw;b-=lr*vb;pts.append((w,b))
    return pts
gd100=run(0.1,100)
o=landscape(70,20,500,260,(14,36),(-10,30),Mraw,29.2,5.6,[(gd100,"#ea580c",2.2)])
o.append('<text x="88" y="40" font-size="10.5" fill="#ea580c" font-weight="700">start (20, 20) · MSE 59.6</text>')
o.append('<text x="560" y="268" font-size="10.5" fill="#0f766e" font-weight="700" text-anchor="end">+ minimum (29.2, 5.6) · MSE 1.28</text>')
R['CONTOUR']="\n    ".join(o)
# terrain
o=['<line x1="30" y1="235" x2="620" y2="235" stroke="#1b2333" stroke-width="1.5"/><line x1="30" y1="235" x2="30" y2="20" stroke="#1b2333" stroke-width="1.5"/>',
   '<text x="325" y="258" font-size="11" text-anchor="middle" fill="#1b2333">parameter w</text>',
   '<text x="18" y="130" font-size="11" text-anchor="middle" fill="#1b2333" transform="rotate(-90 18 130)">loss</text>',
   '<path d="M40,30 C80,50 110,160 150,160 C185,160 195,108 225,108 C250,108 255,118 300,120 C345,122 370,150 400,150 C430,150 450,215 500,215 C545,215 575,100 610,40" fill="none" stroke="#1e3a8a" stroke-width="3"/>']
for x,y,lab,col,dy in [(150,160,"local minimum","#c62828",28),(300,120,"plateau","#d97706",-22),(400,150,"saddle-like flat point","#6d28d9",-22),(500,215,"global minimum","#0f766e",-24)]:
    o.append(f'<circle cx="{x}" cy="{y-7}" r="7" fill="{col}"/>')
    o.append(f'<text x="{x}" y="{y+dy}" font-size="11" font-weight="700" fill="{col}" text-anchor="middle">{lab}</text>')
o.append('<text x="150" y="203" font-size="10" fill="#5b6577" text-anchor="middle">slope 0: stuck here</text>')
R['TERRAIN']="\n    ".join(o)
# LR panels
def bowl(ox,lr,n,title,col,verdict):
    fx=lambda w:ox+20+(w+1.5)/9*180; fy=lambda L:190-L/20*160
    o=[f'<text x="{ox+110}" y="16" font-size="12.5" font-weight="800" fill="{col}" text-anchor="middle">{title}</text>',
       f'<line x1="{ox+20}" y1="190" x2="{ox+200}" y2="190" stroke="#1b2333" stroke-width="1.2"/>',
       '<path d="M'+" L".join(f"{f(fx(w/10))},{f(fy((w/10-3)**2+1))}" for w in range(-15,76) if (w/10-3)**2+1<=20.5)+'" fill="none" stroke="#1e3a8a" stroke-width="2.5"/>']
    w=5.0;pts=[w]
    for _ in range(n): w=w-lr*2*(w-3);pts.append(w)
    q=[(fx(w),fy((w-3)**2+1)) for w in pts]
    o.append(f'<path d="M'+" L".join(f"{f(x)},{f(y)}" for x,y in q)+f'" fill="none" stroke="#ea580c" stroke-width="1.8" stroke-dasharray="4 3"/>')
    for i,(x,y) in enumerate(q): o.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="{5 if i==0 else 4}" fill="{"#1b2333" if i==0 else "#ea580c"}"/>')
    o.append(f'<text x="{ox+110}" y="210" font-size="10.5" fill="#1b2333" text-anchor="middle">η = {lr}</text>')
    o.append(f'<text x="{ox+110}" y="226" font-size="10.5" font-weight="700" fill="{col}" text-anchor="middle">{verdict}</text>')
    return o
R['LR']="\n    ".join(bowl(0,0.05,6,"Too small","#d97706","creeps towards the bottom")+bowl(230,0.9,5,"Too large","#c62828","bounces wall to wall")+bowl(460,1.1,4,"Far too large","#7f1d1d","climbs out: diverges"))
# SGD
sg=run(0.1,100,batch=1,seed=7)
o=landscape(50,30,260,210,(14,36),(-10,30),Mraw,29.2,5.6,[(run(0.1,100),"#1e3a8a",2)],"Batch: all 5 oranges per step")
o+=landscape(400,30,260,210,(14,36),(-10,30),Mraw,29.2,5.6,[(sg,"#ea580c",1.6)],"Stochastic: 1 random orange per step")
R['SGD']="\n    ".join(o)
# momentum
o=landscape(50,30,260,210,(14,36),(-10,30),Mraw,29.2,5.6,[(run(0.02,100),"#1e3a8a",2)],"Plain gradient descent")
o+=landscape(400,30,260,210,(14,36),(-10,30),Mraw,29.2,5.6,[(run(0.02,100,beta=0.9),"#ea580c",2)],"With momentum (β = 0.9)")
o.append('<text x="180" y="292" font-size="10.5" fill="#1e3a8a" font-weight="700" text-anchor="middle">after 100 steps: MSE 13.9</text>')
o.append('<text x="530" y="292" font-size="10.5" fill="#ea580c" font-weight="700" text-anchor="middle">after 100 steps: MSE 1.28</text>')
R['MOM']="\n    ".join(o)
# scale
Xc=[x-2 for x in X]
o=landscape(50,30,260,200,(14,36),(-10,30),Mraw,29.2,5.6,[(run(0.1,20),"#ea580c",2)],"Raw weight: a ravine")
o+=landscape(400,30,260,200,(14,36),(44,84),[[0.5,0],[0,1]],29.2,64,[(run(0.1,20,start=(20,60),xs=Xc),"#ea580c",2)],"Centred weight: a round bowl",blabel="b (centred model)")
R['SCALE']="\n    ".join(o)
# early stopping
fx=lambda t:60+t*5.2; fy=lambda L:220-L*190
tr=[0.12+0.88*math.exp(-t/18) for t in range(101)]
va=[0.3+0.75*math.exp(-t/14)+0.0035*max(0,t-30)**1.15 for t in range(101)]
best=min(range(101),key=lambda t:va[t])
o=[f'<line x1="60" y1="220" x2="585" y2="220" stroke="#1b2333" stroke-width="1.5"/><line x1="60" y1="220" x2="60" y2="20" stroke="#1b2333" stroke-width="1.5"/>',
   '<text x="322" y="248" font-size="11" text-anchor="middle">epoch</text>','<text x="40" y="120" font-size="11" text-anchor="middle" transform="rotate(-90 40 120)">loss</text>',
   '<path d="M'+" L".join(f"{f(fx(t))},{f(fy(L))}" for t,L in enumerate(tr))+'" fill="none" stroke="#1e3a8a" stroke-width="2.5"/>',
   '<path d="M'+" L".join(f"{f(fx(t))},{f(fy(L))}" for t,L in enumerate(va))+'" fill="none" stroke="#ea580c" stroke-width="2.5"/>',
   f'<line x1="{f(fx(best))}" y1="25" x2="{f(fx(best))}" y2="220" stroke="#0f766e" stroke-width="2" stroke-dasharray="5 3"/>',
   f'<text x="{f(fx(best)+6)}" y="40" font-size="11" font-weight="700" fill="#0f766e">stop here: best validation loss</text>',
   f'<text x="{f(fx(100))}" y="{f(fy(tr[100])+16)}" font-size="11" font-weight="700" fill="#1e3a8a" text-anchor="end">training loss</text>',
   f'<text x="{f(fx(100))}" y="{f(fy(va[100])-8)}" font-size="11" font-weight="700" fill="#ea580c" text-anchor="end">validation loss</text>',
   f'<text x="{f(fx(80))}" y="{f(fy(0.75))}" font-size="10.5" fill="#c62828" text-anchor="middle">overfitting zone</text>']
for t in range(0,101,20): o.append(f'<text x="{f(fx(t))}" y="234" font-size="9.5" fill="#5b6577" text-anchor="middle">{t}</text>')
R['EARLY']="\n    ".join(o)
# softmax
sc=[("orange",2.0,"#f59e0b"),("apple",1.0,"#c62828"),("banana",0.1,"#eab308")]
ex=[math.exp(v) for _,v,_ in sc];tot=sum(ex)
o=['<text x="150" y="18" font-size="12.5" font-weight="800" fill="#1e3a8a" text-anchor="middle">Scores z</text>',
   '<text x="490" y="18" font-size="12.5" font-weight="800" fill="#1e3a8a" text-anchor="middle">Softmax probabilities</text>',
   '<path d="M290,110 L350,110" stroke="#1b2333" stroke-width="2.5"/><path d="M342,102 L352,110 L342,118" fill="none" stroke="#1b2333" stroke-width="2.5"/>',
   '<text x="320" y="96" font-size="10.5" fill="#5b6577" text-anchor="middle">softmax</text>']
for i,(n,v,c) in enumerate(sc):
    y=40+i*52
    o.append(f'<text x="70" y="{y+20}" font-size="11.5" text-anchor="end" font-weight="700">{n}</text><rect x="80" y="{y+4}" width="{f(v*90)}" height="24" rx="3" fill="{c}"/><text x="{f(86+v*90)}" y="{y+21}" font-size="11.5" font-weight="700">{v}</text>')
    p=ex[i]/tot
    o.append(f'<text x="410" y="{y+20}" font-size="11.5" text-anchor="end" font-weight="700">{n}</text><rect x="420" y="{y+4}" width="{f(p*260)}" height="24" rx="3" fill="{c}"/><text x="{f(426+p*260)}" y="{y+21}" font-size="11.5" font-weight="700">{p:.2f}</text>')
o.append('<text x="490" y="205" font-size="10.5" fill="#5b6577" text-anchor="middle">all positive, sum = 1</text>')
R['SOFTMAX']="\n    ".join(o)
# diagnose
rnd=random.Random(3)
def curve(fn,n=100): return [fn(t)+rnd.uniform(-0.012,0.012) for t in range(n+1)]
cA=[0.75+0.06*math.sin(2.1*t)*(1+t/12)+(0.02*math.exp((t-35)/4) if t>35 else 0) for t in range(61)]
panels=[("A",[(cA,"#1e3a8a")],60),("B",[(curve(lambda t:0.95-0.0045*t),"#1e3a8a")],100),
        ("C",[(curve(lambda t:0.12+0.85*math.exp(-t/12)),"#1e3a8a"),(curve(lambda t:0.2+0.8*math.exp(-t/12)),"#ea580c")],100),
        ("D",[(curve(lambda t:0.04+0.92*math.exp(-t/14)),"#1e3a8a"),(curve(lambda t:0.32+0.65*math.exp(-t/12)+0.006*max(0,t-28)),"#ea580c")],100)]
o=[]
for k,(name,cs,n) in enumerate(panels):
    ox=50+(k%2)*330;oy=20+(k//2)*195;W=270;H=150
    fx=lambda t,ox=ox,n=n:ox+t/n*W; fy=lambda L,oy=oy:oy+H-L/1.2*H
    o.append(f'<clipPath id="dg{k}"><rect x="{ox}" y="{oy}" width="{W}" height="{H}"/></clipPath>')
    o.append(f'<rect x="{ox}" y="{oy}" width="{W}" height="{H}" fill="#f6f8fb" stroke="#1b2333" stroke-width="1.2"/>')
    o.append(f'<text x="{ox+10}" y="{oy+22}" font-size="16" font-weight="800" fill="#1b2333">{name}</text>')
    for c,col in cs:
        o.append(f'<path clip-path="url(#dg{k})" d="M'+" L".join(f"{f(fx(t))},{f(fy(L))}" for t,L in enumerate(c))+f'" fill="none" stroke="{col}" stroke-width="2.2"/>')
    o.append(f'<text x="{ox+W/2}" y="{oy+H+15}" font-size="10" fill="#5b6577" text-anchor="middle">training step →</text>')
    o.append(f'<text x="{ox-10}" y="{oy+H/2}" font-size="10" fill="#5b6577" text-anchor="middle" transform="rotate(-90 {ox-10} {oy+H/2})">loss</text>')
R['DIAG']="\n    ".join(o)
# cover
P=lambda w,b:(40+(w-14)/22*340, 240-(b+10)/40*230)
o=[f'<path d="{ellipse(Mraw,29.2,5.6,L,P)}" fill="none" stroke="#9fb6f7" stroke-opacity="0.55" stroke-width="1.5"/>' for L in (1,4,12,30,70,140,260)]
q=[P(w,b) for w,b in run(0.02,100,beta=0.9)]
o.append('<path d="M'+" L".join(f"{f(x)},{f(y)}" for x,y in q)+'" fill="none" stroke="#ffffff" stroke-width="3.5" stroke-linejoin="round"/>')
o.append(f'<circle cx="{f(q[0][0])}" cy="{f(q[0][1])}" r="8" fill="#fb923c"/>')
x,y=P(29.2,5.6);o.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="8" fill="#ffffff"/>')
R['COVERART']='<defs><clipPath id="cv"><rect x="0" y="0" width="400" height="260"/></clipPath></defs><g clip-path="url(#cv)">'+"\n    ".join(o)+'</g>'
for k,v in R.items():
    assert '{{'+k+'}}' in s,k; s=s.replace('{{'+k+'}}',v)
assert '{{' not in s
open(out,'w').write(s);print('ok',best)
