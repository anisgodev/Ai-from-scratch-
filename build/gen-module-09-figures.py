import math,sys,os,html,subprocess
src,out=sys.argv[1],sys.argv[2]
s=open(src).read()
f=lambda v:f"{v:.1f}"
R={}
INK="#1b2333";MUT="#5b6577";BLUE="#1e3a8a";TEAL="#0f766e";ORA="#ea580c";ORANGE="#f59e0b";BG="#f6f8fb";LBL="#eef2ff";PUR="#6d28d9"
def T(x,y,t,size=10.5,fill=INK,anchor="start",weight=None,extra=""):
    w=f' font-weight="{weight}"' if weight else ''
    return f'<text x="{f(x)}" y="{f(y)}" font-size="{size}" fill="{fill}" text-anchor="{anchor}"{w}{extra}>{t}</text>'
def halo(x,y,t,size=10.5,fill=INK,anchor="middle",weight="700"):
    return T(x,y,t,size,fill,anchor,weight,' stroke="#ffffff" stroke-width="4" paint-order="stroke"')
ARR=lambda i,col:f'<marker id="{i}" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 Z" fill="{col}"/></marker>'
def arrow(x1,y1,x2,y2,mk="m9",col=MUT,w=1.8):
    return f'<line x1="{f(x1)}" y1="{f(y1)}" x2="{f(x2)}" y2="{f(y2)}" stroke="{col}" stroke-width="{w}" marker-end="url(#{mk})"/>'
def rbox(x,y,w,h,fill,stroke,rx=8,sw=1.5):
    return f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
def tw(t,size): return len(t)*size*0.56+14
# ---------- TOKENS ----------
o=[f'<defs>{ARR("m9",MUT)}</defs>']
sent="The apple was unpeelable!"
o.append(T(340,30,f"“{sent}”",14,INK,"middle","700"))
toks=[("The",464),(" apple",17180),(" was",373),(" un",555),("peel",431),("able",540),("!",0)]
ids=[791,23182,574,653,68,  # placeholder unused
     ]
ids=[464,17180,373,555,30089,540,0]
x=40;pos=[]
for t,_ in toks:
    w=max(48,tw(t.replace(" ","␣"),12));pos.append((x,w));x+=w+10
tot=x-10;shift=(680-tot)/2-40
o.append(arrow(340,40,340,62))
cols=[LBL,LBL,LBL,"#fff7e6","#fff7e6","#fff7e6",LBL];strokes=[BLUE,BLUE,BLUE,ORA,ORA,ORA,BLUE]
for k,((t,_),(x,w)) in enumerate(zip(toks,pos)):
    x+=shift
    o.append(rbox(x,70,w,32,cols[k],strokes[k]))
    o.append(T(x+w/2,91,t.replace(" ","␣"),12,strokes[k],"middle","700"))
    o.append(arrow(x+w/2,104,x+w/2,128))
    o.append(rbox(x,132,w,28,"#ffffff","#c9d3e3"))
    o.append(T(x+w/2,151,str(ids[k]),11,INK,"middle","700"))
o.append(T(30,91,"tokens",10.5,MUT,"start","700"));o.append(T(30,151,"ids",10.5,MUT,"start","700"))
x0=pos[3][0]+shift;x1=pos[5][0]+pos[5][1]+shift
o.append(f'<path d="M{f(x0)},{176} L{f(x0)},{182} L{f(x1)},{182} L{f(x1)},{176}" fill="none" stroke="{ORA}" stroke-width="1.5"/>')
o.append(T((x0+x1)/2,196,"a rare word, built from 3 frequent pieces",10,ORA,"middle","700"))
o.append(T(pos[0][0]+shift,196,"␣ = space",9.5,MUT,"start"))
R['TOKENS']="\n    ".join(o)
# ---------- EMBED ----------
o=[f'<defs>{ARR("m9",MUT)}{ARR("mp",PUR)}</defs>']
ox,oy,W,H=60,15,420,240
xr=(-1.2,1.2);yr=(-1.1,1.1)
P=lambda x,y:(ox+(x-xr[0])/(xr[1]-xr[0])*W, oy+H-(y-yr[0])/(yr[1]-yr[0])*H)
o.append(f'<rect x="{ox}" y="{oy}" width="{W}" height="{H}" fill="{BG}" stroke="{INK}" stroke-width="1.2"/>')
a,b=P(0,yr[0]);c,d=P(0,yr[1]);o.append(f'<line x1="{f(a)}" y1="{f(b)}" x2="{f(c)}" y2="{f(d)}" stroke="#d6dce8"/>')
a,b=P(xr[0],0);c,d=P(xr[1],0);o.append(f'<line x1="{f(a)}" y1="{f(b)}" x2="{f(c)}" y2="{f(d)}" stroke="#d6dce8"/>')
groups=[("fruits",TEAL,[("apple",0.9,0.8),("pear",0.8,0.9),("orange",0.95,0.6),("banana",0.7,0.75)]),
        ("vehicles",BLUE,[("car",-0.6,0.7),("bus",-0.75,0.8),("bike",-0.5,0.55)]),
        ("colours",ORA,[("red",0.55,-0.25),("green",0.4,-0.4),("yellow",0.6,-0.45)])]
for g,col,ws in groups:
    for w_,x,y in ws:
        px,py=P(x,y);o.append(f'<circle cx="{f(px)}" cy="{f(py)}" r="4.5" fill="{col}"/>')
        o.append(T(px+7,py-5,w_,10,col,"start","700"))
for w_,x,y in (("man",-0.8,-0.55),("woman",-0.55,-0.3),("king",-0.95,-0.9),("queen",-0.7,-0.65)):
    px,py=P(x,y);o.append(f'<circle cx="{f(px)}" cy="{f(py)}" r="4.5" fill="{PUR}"/>')
    o.append(T(px+(7 if w_ in ("woman","queen") else -7),py+(4),w_,10,PUR,"start" if w_ in ("woman","queen") else "end","700"))
for a_,b_ in (((-0.8,-0.55),(-0.55,-0.3)),((-0.95,-0.9),(-0.7,-0.65))):
    p1=P(*a_);p2=P(*b_);dx=p2[0]-p1[0];dy=p2[1]-p1[1];L=math.hypot(dx,dy)
    o.append(arrow(p1[0]+dx/L*6,p1[1]+dy/L*6,p2[0]-dx/L*7,p2[1]-dy/L*7,"mp",PUR,1.8))
lx=ox+W+25
for k,(g,col,_) in enumerate(groups+[("gender pairs",PUR,None)]):
    o.append(f'<circle cx="{lx}" cy="{60+k*22}" r="5" fill="{col}"/>');o.append(T(lx+10,64+k*22,g,10.5,INK))
o.append(T(lx-5,170,"same arrow:",10.5,PUR,"start","700"))
o.append(T(lx-5,186,"man → woman",10,MUT));o.append(T(lx-5,201,"king → queen",10,MUT))
o.append(T(ox+W/2,oy+H+16,"dimension 1",10,MUT,"middle"))
o.append(T(ox-12,oy+H/2,"dimension 2",10,MUT,"middle",extra=f' transform="rotate(-90 {ox-12} {oy+H/2})"'))
R['EMBED']="\n    ".join(o)
# ---------- RNN ----------
o=[f'<defs>{ARR("m9",MUT)}{ARR("mo",ORA)}</defs>']
words=["The","apple","was","ripe"]
xs=[130,270,410,550]
o.append(rbox(18,82,56,40,"#ffffff","#c9d3e3"));o.append(T(46,107,"h0 = 0",10,MUT,"middle","700"))
prev=74
for k,(x,w_) in enumerate(zip(xs,words)):
    o.append(rbox(x-45,77,90,50,"#ecfdf5",TEAL,10,1.8));o.append(T(x,99,"RNN cell",11,TEAL,"middle","800"));o.append(T(x,115,"W, U, b",9.5,TEAL,"middle"))
    o.append(arrow(prev+2,102,x-47,102,"mo",ORA,2.2))
    o.append(halo((prev+x-45)/2,94,f"h{k}",10,ORA))
    o.append(rbox(x-35,165,70,28,LBL,BLUE));o.append(T(x,184,w_,11,BLUE,"middle","700"))
    o.append(arrow(x,163,x,129))
    o.append(T(x+6,150,f"x{k+1}",9.5,BLUE,"start","700"))
    prev=x+45
o.append(arrow(prev+2,102,prev+42,102,"mo",ORA,2.2));o.append(halo(prev+22,94,"h4",10,ORA))
o.append(T(prev+50,106,"summary",10,ORA,"start","700"))
o.append(T(340,40,"the hidden state h carries the memory, one step at a time →",11,ORA,"middle","800"))
R['RNN']="\n    ".join(o)
# ---------- ATTN ----------
o=[]
sw=["The","apple","fell","from","the","tree","because","it","was","ripe"]
n=len(sw)
import random
rnd=random.Random(2)
M=[]
special={7:{1:0.62,5:0.12,7:0.1},2:{1:0.45,5:0.2,2:0.12},9:{7:0.3,1:0.35,9:0.12},5:{4:0.4,5:0.25,3:0.15},1:{0:0.45,1:0.35}}
for i in range(n):
    row=[rnd.uniform(0.2,1.0) for _ in range(n)]
    sp=special.get(i,{i:0.4,max(0,i-1):0.25})
    rest=1-sum(sp.values());tot=sum(row[j] for j in range(n) if j not in sp)
    M.append([sp[j] if j in sp else rest*row[j]/tot for j in range(n)])
c=22;gx,gy=210,40
for i in range(n):
    o.append(T(gx-8,gy+i*c+c/2+4,sw[i],10.5,ORA if i==7 else INK,"end","800" if i==7 else "500"))
    for j in range(n):
        v=M[i][j];t=min(1,v/0.6)
        r=int(246-(246-30)*t);g=int(248-(248-58)*t);b=int(251-(251-138)*t)
        o.append(f'<rect x="{gx+j*c}" y="{gy+i*c}" width="{c-1}" height="{c-1}" fill="rgb({r},{g},{b})"/>')
for j in range(n):
    x=gx+j*c+c/2;o.append(T(x,gy-6,sw[j],10,TEAL if j==1 else INK,"start","800" if j==1 else "500",f' transform="rotate(-50 {f(x)} {gy-6})"'))
o.append(f'<rect x="{gx-1}" y="{gy+7*c-1}" width="{n*c+1}" height="{c+1}" fill="none" stroke="{ORA}" stroke-width="2"/>')
o.append(f'<rect x="{gx+1*c-1}" y="{gy+7*c-1}" width="{c+1}" height="{c+1}" fill="none" stroke="{ORA}" stroke-width="3"/>')
o.append(T(gx+n*c+14,gy+7*c+15,"“it” → “apple”: 62%",11,ORA,"start","800"))
o.append(T(gx-120,gy+n*c+20,"each row: one word looking at all the words (weights add up to 1)",10,MUT,"start"))
R['ATTN']="\n    ".join(o)
# ---------- POSENC ----------
o=[]
npos,dm=40,32
c=13.5/2;gx,gy=90,22
cw=500/dm;ch=170/npos
for p in range(npos):
    for i in range(dm):
        k=i//2;ang=p/(10000**(2*k/dm))
        v=math.sin(ang) if i%2==0 else math.cos(ang)
        t=(v+1)/2
        r=int(234+(30-234)*t);g=int(88+(58-88)*t) if t>0.5 else int(88+(246-88)*(1-2*t)*0+ (246-88)*(0.5-t)*2*0) ;b=int(12+(138-12)*t)
        # diverging orange (-1) -> white (0) -> blue (+1)
        if v>=0: col=(int(246-(246-30)*v),int(248-(248-58)*v),int(251-(251-138)*v))
        else: col=(int(246-(246-234)*(-v)),int(248-(248-88)*(-v)),int(251-(251-12)*(-v)))
        o.append(f'<rect x="{f(gx+i*cw)}" y="{f(gy+p*ch)}" width="{f(cw+0.3)}" height="{f(ch+0.3)}" fill="rgb{col}"/>')
o.append(f'<rect x="{gx}" y="{gy}" width="500" height="170" fill="none" stroke="{INK}" stroke-width="1.2"/>')
for p in (0,10,20,30,39):
    o.append(T(gx-6,gy+p*ch+ch/2+3.5,str(p),9.5,MUT,"end"))
for i in (0,8,16,24,31):
    o.append(T(gx+i*cw+cw/2,gy+170+13,str(i),9.5,MUT,"middle"))
o.append(T(gx+250,gy+170+28,"dimension of the position vector (fast waves → slow waves)",10,INK,"middle"))
o.append(T(gx-38,gy+85,"position",10,INK,"middle",extra=f' transform="rotate(-90 {gx-38} {gy+85})"'))
lx=gx+515
for k,(lab,col) in enumerate((("+1","rgb(30,58,138)"),("0","rgb(246,248,251)"),("−1","rgb(234,88,12)"))):
    o.append(f'<rect x="{lx}" y="{gy+20+k*26}" width="16" height="16" fill="{col}" stroke="#c9d3e3"/>');o.append(T(lx+22,gy+32+k*26,lab,10,INK))
R['POSENC']="\n    ".join(o)
# ---------- BLOCK ----------
o=[f'<defs>{ARR("m9",MUT)}</defs>']
cx=200
items=[(285,"tokens → embeddings + positions",LBL,BLUE),
       (210,"multi-head self-attention (masked)","#ecfdf5",TEAL),
       (160,"add &amp; layer norm","#ffffff","#9aa3b2"),
       (118,"feed-forward network","#fff7e6",ORA),
       (76,"add &amp; layer norm","#ffffff","#9aa3b2"),
       (22,"linear + softmax → next token",LBL,BLUE)]
for y,t,fill,st in items:
    h=30 if "norm" not in t else 22
    o.append(rbox(cx-120,y-h/2,240,h,fill,st,7))
    o.append(T(cx,y+4,t,10.5,st if st!="#9aa3b2" else MUT,"middle","700"))
for y1,y2 in ((270,226),(194,172),(148,134),(102,88),(64,38)):
    o.append(arrow(cx,y1,cx,y2+1))
o.append(f'<rect x="{cx-140}" y="58" width="280" height="178" rx="12" fill="none" stroke="{PUR}" stroke-width="1.8" stroke-dasharray="6 4"/>')
o.append(T(cx+148,150,"× N blocks",12,PUR,"start","800"))
o.append(T(cx+148,166,"(GPT-3: 96)",10,PUR,"start"))
# residual paths
for ya,yb in ((246,160),(140,76)):
    o.append(f'<path d="M{cx-120},{ya} L{cx-132},{ya} L{cx-132},{yb} L{cx-121},{yb}" fill="none" stroke="#9aa3b2" stroke-width="1.4" marker-end="url(#m9)"/>')
o.append(T(cx-140,205,"residual",9,MUT,"end"))
# causal mask
mw=["The","apple","is","red"];c=36;gx,gy=470,80
o.append(T(gx+2*c,40,"causal mask",12,BLUE,"middle","800"))
o.append(T(gx+2*c,56,"(rows attend to columns)",9.5,MUT,"middle"))
for i in range(4):
    o.append(T(gx-8,gy+i*c+c/2+4,mw[i],10.5,INK,"end","700"))
    for j in range(4):
        ok=j<=i
        o.append(f'<rect x="{gx+j*c}" y="{gy+i*c}" width="{c-2}" height="{c-2}" rx="3" fill="{"#3657b8" if ok else "#e5e7eb"}"/>')
        o.append(T(gx+j*c+c/2-1,gy+i*c+c/2+4,"✓" if ok else "×",12,"#ffffff" if ok else "#9aa3b2","middle","800"))
for j in range(4):
    o.append(T(gx+j*c+c/2-1,gy+4*c+14,mw[j],10,INK,"middle","700"))
R['BLOCK']="\n    ".join(o)
# ---------- TEMP ----------
o=[]
logits=[("red",2.0),("sweet",1.5),("green",1.0),("blue",-1.0)]
def sm(T_):
    e=[math.exp(l/T_) for _,l in logits];s_=sum(e);return [x/s_ for x in e]
for k,T_ in enumerate((0.5,1,2)):
    ox=40+k*215;oy=30;W=180;H=150
    ps=sm(T_)
    o.append(T(ox+W/2,oy-10,f"temperature {T_:g}",12,[BLUE,TEAL,ORA][k],"middle","800"))
    o.append(f'<line x1="{ox}" y1="{oy+H}" x2="{ox+W}" y2="{oy+H}" stroke="{INK}" stroke-width="1.2"/>')
    for g in (0.25,0.5,0.75):
        y=oy+H-g/0.8*H;o.append(f'<line x1="{ox}" y1="{f(y)}" x2="{ox+W}" y2="{f(y)}" stroke="#e5e7eb"/>')
        if k==0: o.append(T(ox-5,y+3.5,f"{g:.2f}",9,MUT,"end"))
    for j,((w_,_),p) in enumerate(zip(logits,ps)):
        bw=32;x=ox+12+j*42;h=p/0.8*H
        o.append(f'<rect x="{x}" y="{f(oy+H-h)}" width="{bw}" height="{f(max(h,0.8))}" fill="{[BLUE,TEAL,ORA][k]}" fill-opacity="{0.9-0.15*j}"/>')
        o.append(T(x+bw/2,oy+H-h-4,f"{p:.2f}",9.5,INK,"middle","700"))
        o.append(T(x+bw/2,oy+H+14,w_,10,MUT,"middle"))
R['TEMP']="\n    ".join(o)
# ---------- COVER ----------
o=[]
cw_=["the","apple","fell","because","it","was","ripe"]
xs=[22+k*53 for k in range(7)]
for k,w_ in enumerate(cw_):
    o.append(f'<rect x="{xs[k]-4}" y="200" width="48" height="26" rx="6" fill="#ffffff" fill-opacity="{0.95 if k in (1,4) else 0.25}"/>')
    o.append(T(xs[k]+20,217,w_,10,"#1e3a8a" if k in (1,4) else "#ffffff","middle","700"))
for k,wt in enumerate((0.15,0.95,0.3,0.1,0.25,0.12,0.4)):
    if k==4: continue
    x1=xs[4]+21;x2=xs[k]+21;h=40+abs(x1-x2)*0.55
    o.append(f'<path d="M{x1},196 C{x1},{196-h} {x2},{196-h} {x2},196" fill="none" stroke="{"#fb923c" if k==1 else "#ffffff"}" stroke-opacity="{1 if k==1 else 0.35}" stroke-width="{1+wt*6:.1f}"/>')
R['COVERART']="\n    ".join(o)
# ---------- CODE ----------
d=os.path.dirname(os.path.abspath(out));fp=os.path.join(d,'attention_demo.py')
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
open(out,'w').write(s);print('ok')
