import math,sys,html,subprocess,os
src,out=sys.argv[1],sys.argv[2]
s=open(src).read()
f=lambda v:f"{v:.1f}"
R={}
X=[1.0,1.5,2.0,2.5,3.0];Y=[35,50,62,80,93]
def axes(ox,oy,W,H,xt,yt,xl,yl,fx,fy):
    o=[f'<line x1="{ox}" y1="{oy}" x2="{ox+W}" y2="{oy}" stroke="#1b2333" stroke-width="1.5"/>',
       f'<line x1="{ox}" y1="{oy}" x2="{ox}" y2="{oy-H}" stroke="#1b2333" stroke-width="1.5"/>']
    o+=[f'<text x="{f(fx(v))}" y="{oy+14}" font-size="10" fill="#5b6577" text-anchor="middle">{l}</text>' for v,l in xt]
    o+=[f'<text x="{ox-6}" y="{f(fy(v)+3.5)}" font-size="10" fill="#5b6577" text-anchor="end">{l}</text>' for v,l in yt]
    o.append(f'<text x="{ox+W/2}" y="{oy+30}" font-size="11" fill="#1b2333" text-anchor="middle">{xl}</text>')
    o.append(f'<text x="{ox-34}" y="{oy-H/2}" font-size="11" fill="#1b2333" text-anchor="middle" transform="rotate(-90 {ox-34} {oy-H/2})">{yl}</text>')
    return o
def regpanel(ox,w,b,title,col,mse):
    fx=lambda x:ox+50+(x-0.5)*100; fy=lambda y:240-(y-20)*2.2
    o=[f'<text x="{ox+175}" y="16" text-anchor="middle" font-size="13" font-weight="800" fill="{col}">{title}</text>',
       f'<text x="{ox+175}" y="32" text-anchor="middle" font-size="10.5" fill="#1b2333">MSE = {mse}</text>']
    o+=axes(ox+50,240,300,190,[(x,str(x)) for x in (0.5,1,1.5,2,2.5,3,3.5) if x!=0.5],[(v,str(v)) for v in (20,40,60,80,100)],"weight (100 g)","juice (ml)",fx,fy)
    o.append(f'<line x1="{f(fx(0.6))}" y1="{f(fy(w*0.6+b))}" x2="{f(fx(3.2))}" y2="{f(fy(w*3.2+b))}" stroke="{col}" stroke-width="2.5"/>')
    for x,y in zip(X,Y):
        o.append(f'<line x1="{f(fx(x))}" y1="{f(fy(y))}" x2="{f(fx(x))}" y2="{f(fy(w*x+b))}" stroke="#c62828" stroke-width="2"/>')
        o.append(f'<circle cx="{f(fx(x))}" cy="{f(fy(y))}" r="5.5" fill="#f59e0b" stroke="#9a5b00" stroke-width="1.2"/>')
    return o
R['REGFIT']="\n    ".join(regpanel(0,20,20,"A · Guess: w = 20, b = 20","#1e3a8a","59.6")+regpanel(340,29.2,5.6,"B · Best line: w = 29.2, b = 5.6","#0f766e","1.28"))
# GD lines + mse curve
w,b=20,20;snap={};ms=[]
mse=lambda w,b:sum((w*x+b-y)**2 for x,y in zip(X,Y))/5
for t in range(501):
    if t in (0,1,10,50,500): snap[t]=(w,b)
    ms.append(mse(w,b))
    e=[w*x+b-y for x,y in zip(X,Y)]
    dw=0.4*sum(ei*x for ei,x in zip(e,X)); db=0.4*sum(e); w-=0.1*dw; b-=0.1*db
fx=lambda x:50+(x-0.5)*100*0.9; fy=lambda y:240-(y-20)*2.2
o=['<text x="165" y="16" text-anchor="middle" font-size="13" font-weight="800" fill="#1e3a8a">Lines during training</text>']
o+=axes(50,240,270,190,[(x,str(x)) for x in (1,1.5,2,2.5,3,3.5)],[(v,str(v)) for v in (20,40,60,80,100)],"weight (100 g)","juice (ml)",fx,fy)
cols={0:"#c9d3e3",1:"#9fb6f7",10:"#6b8be0",50:"#3657b8",500:"#0f766e"}
for t,(w,b) in snap.items():
    o.append(f'<line x1="{f(fx(0.6))}" y1="{f(fy(w*0.6+b))}" x2="{f(fx(3.4))}" y2="{f(fy(w*3.4+b))}" stroke="{cols[t]}" stroke-width="{3 if t==500 else 2}"/>')
    o.append(f'<text x="{f(fx(3.42))}" y="{f(fy(w*3.4+b)+4)}" font-size="9.5" fill="{cols[t] if t else "#5b6577"}" font-weight="700">{t}</text>')
for x,y in zip(X,Y): o.append(f'<circle cx="{f(fx(x))}" cy="{f(fy(y))}" r="5" fill="#f59e0b" stroke="#9a5b00" stroke-width="1.2"/>')
gx=lambda t:420+t/500*230; gy=lambda m:240-m/60*190
o.append('<text x="535" y="16" text-anchor="middle" font-size="13" font-weight="800" fill="#1e3a8a">MSE after each step</text>')
o+=axes(420,240,230,190,[(t,str(t)) for t in (0,100,200,300,400,500)],[(v,str(v)) for v in (0,20,40,60)],"step","MSE",gx,gy)
o.append('<path d="M'+" L".join(f"{f(gx(t))},{f(gy(m))}" for t,m in enumerate(ms))+'" fill="none" stroke="#ea580c" stroke-width="2.5"/>')
o.append(f'<text x="{f(gx(480))}" y="{f(gy(1.28)-8)}" text-anchor="end" font-size="10" fill="#0f766e" font-weight="700">minimum 1.28</text>')
R['GDLINES']="\n    ".join(o)
# cross-entropy curve
fx=lambda p:70+p*480; fy=lambda L:230-L*42
o=axes(70,230,490,200,[(v/10,str(v/10)) for v in range(0,11,2)],[(v,str(v)) for v in range(0,5)],"probability the model gave to the true answer","loss",fx,fy)
o.append('<path d="M'+" L".join(f"{f(fx(p/1000))},{f(fy(-math.log(p/1000)))}" for p in range(15,1001,5))+'" fill="none" stroke="#1e3a8a" stroke-width="3"/>')
for p,lab,anc,dx in [(0.05,"0.05 → 3.00","start",10),(0.5,"0.5 → 0.69 (know-nothing)","start",10),(0.97,"0.97 → 0.03","end",-8)]:
    L=-math.log(p); o.append(f'<circle cx="{f(fx(p))}" cy="{f(fy(L))}" r="6" fill="#ea580c"/>')
    o.append(f'<text x="{f(fx(p)+dx)}" y="{f(fy(L)-10)}" text-anchor="{anc}" font-size="11" font-weight="700" fill="#ea580c">{lab}</text>')
o.append(f'<text x="{f(fx(0.2))}" y="60" font-size="11" fill="#c62828" font-weight="700">confident and wrong: huge cost</text>')
o.append(f'<text x="{f(fx(0.98))}" y="168" text-anchor="end" font-size="11" fill="#0f766e" font-weight="700">confident and right: almost free</text>')
R['CE']="\n    ".join(o)
# logistic training
D=[(1.5,.2,0),(2.0,.9,1),(1.6,.85,1),(2.05,.88,1),(1.38,.31,0),(1.9,.47,0)]
sig=lambda z:1/(1+math.exp(-z))
w1=w2=b=0.0;sn={};ls=[]
for t in range(1001):
    if t in (10,100,1000): sn[t]=(w1,w2,b)
    g1=g2=gb=0;L=0
    for a,c,y in D:
        p=sig(w1*a+w2*c+b);L+=-(y*math.log(p)+(1-y)*math.log(1-p));e=p-y;g1+=e*a;g2+=e*c;gb+=e
    ls.append(L/6); w1-=g1/6; w2-=g2/6; b-=gb/6
fx=lambda a:60+(a-1.2)*290; fy=lambda c:240-c*190
o=['<text x="190" y="16" text-anchor="middle" font-size="13" font-weight="800" fill="#1e3a8a">Decision boundary</text>']
o+=axes(60,240,290,190,[(v,str(v)) for v in (1.2,1.4,1.6,1.8,2.0,2.2)],[(v,str(v)) for v in (0,0.5,1)],"weight (100 g)","colour",fx,fy)
cl={10:"#9fb6f7",100:"#3657b8",1000:"#0f766e"}
for t,(w1,w2,b) in sn.items():
    c0=-(w1*1.2+b)/w2; c1=-(w1*2.2+b)/w2
    o.append(f'<line x1="{f(fx(1.2))}" y1="{f(fy(c0))}" x2="{f(fx(2.2))}" y2="{f(fy(c1))}" stroke="{cl[t]}" stroke-width="{3 if t==1000 else 2}" stroke-dasharray="{"" if t==1000 else "6 4"}"/>')
    o.append(f'<text x="{f(fx(2.2)+4)}" y="{f(fy(c1)+(10 if t==100 else 0))}" font-size="10" font-weight="700" fill="{cl[t]}">{t}</text>')
for a,c,y in D:
    if y: o.append(f'<rect x="{f(fx(a)-7)}" y="{f(fy(c)-7)}" width="14" height="14" rx="2" fill="#f59e0b" stroke="#9a5b00" stroke-width="1.2"/>')
    else: o.append(f'<circle cx="{f(fx(a))}" cy="{f(fy(c))}" r="7" fill="#c62828"/>')
gx=lambda t:450+t/1000*200; gy=lambda L:240-L/0.7*190
o.append('<text x="550" y="16" text-anchor="middle" font-size="13" font-weight="800" fill="#1e3a8a">Cross-entropy loss</text>')
o+=axes(450,240,200,190,[(t,str(t)) for t in (0,250,500,750,1000)],[(v,str(v)) for v in (0,0.2,0.4,0.6)],"step","loss",gx,gy)
o.append('<path d="M'+" L".join(f"{f(gx(t))},{f(gy(L))}" for t,L in enumerate(ls))+'" fill="none" stroke="#ea580c" stroke-width="2.5"/>')
o.append(f'<text x="{f(gx(15))}" y="{f(gy(0.693)-6)}" font-size="10" fill="#5b6577">0.69: knows nothing</text>')
R['LOGTRAIN']="\n    ".join(o)
# cover art: scatter + line
pts=[(70,200),(110,185),(150,170),(190,140),(230,128),(270,100),(310,85),(350,60)]
o=['<line x1="50" y1="215" x2="380" y2="45" stroke="#ffffff" stroke-width="4" stroke-linecap="round"/>']
for x,y in pts: o.append(f'<circle cx="{x}" cy="{y+ (8 if x%80 else -8)}" r="9" fill="#fb923c"/>')
R['COVERART']="\n    ".join(o)
# code
code=open(os.path.join(os.path.dirname(os.path.abspath(out)),'train_fruit.py')).read().rstrip()
lines=[]
for ln in code.split('\n'):
    e=html.escape(ln)
    if '#' in ln:
        i=e.index('#'); e=e[:i]+'<span class="c">'+e[i:]+'</span>'
    lines.append(e)
R['CODE']="\n".join(lines)
R['OUTPUT']=html.escape(subprocess.run([sys.executable,'-I',os.path.join(os.path.dirname(os.path.abspath(out)),'train_fruit.py')],capture_output=True,text=True,check=True).stdout.rstrip())
for k,v in R.items():
    assert '{{'+k+'}}' in s,k; s=s.replace('{{'+k+'}}',v)
assert '{{' not in s
open(out,'w').write(s);print('ok')
