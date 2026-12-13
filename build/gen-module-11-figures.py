import math,sys,os,html,subprocess,random,importlib.util
sys_dwb=__import__("sys");sys_dwb.dont_write_bytecode=True
src,out=sys.argv[1],sys.argv[2]
s=open(src).read()
f=lambda v:f"{v:.1f}"
R={}
INK="#1b2333";MUT="#5b6577";BLUE="#1e3a8a";TEAL="#0f766e";ORA="#ea580c";BG="#f6f8fb";LBL="#eef2ff";PUR="#6d28d9";RED="#c62828"
def T(x,y,t,size=10.5,fill=INK,anchor="start",weight=None,extra=""):
    w=f' font-weight="{weight}"' if weight else ''
    return f'<text x="{f(x)}" y="{f(y)}" font-size="{size}" fill="{fill}" text-anchor="{anchor}"{w}{extra}>{t}</text>'
ARR=lambda i,col:f'<marker id="{i}" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 Z" fill="{col}"/></marker>'
def arrow(x1,y1,x2,y2,mk="ma",col=MUT,w=1.8):
    return f'<line x1="{f(x1)}" y1="{f(y1)}" x2="{f(x2)}" y2="{f(y2)}" stroke="{col}" stroke-width="{w}" marker-end="url(#{mk})"/>'
def rbox(x,y,w,h,fill,stroke,rx=10,sw=1.6):
    return f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
def lines(o,x,y,ts,size=10,fill=INK,anchor="middle",weight=None,lh=14):
    for k,t in enumerate(ts): o.append(T(x,y+k*lh,t,size,fill,anchor,weight))
DEF=f'<defs>{ARR("ma",MUT)}{ARR("mo",ORA)}{ARR("mt",TEAL)}{ARR("mb",BLUE)}</defs>'
d=os.path.dirname(os.path.abspath(out));fp=os.path.join(d,'qlearn.py')
spec=importlib.util.spec_from_file_location("qlearn",fp);ql=importlib.util.module_from_spec(spec);spec.loader.exec_module(ql)
# ---------- LOOP ----------
o=[DEF]
o.append(rbox(60,70,170,80,LBL,BLUE,14));lines(o,145,104,["AGENT","orchard robot"],12,BLUE,weight="800",lh=18)
o.append(rbox(450,70,170,80,"#ecfdf5",TEAL,14));lines(o,535,104,["ENVIRONMENT","the orchard"],12,TEAL,weight="800",lh=18)
o.append(f'<path d="M145,68 C145,20 535,20 535,66" fill="none" stroke="{ORA}" stroke-width="2.2" marker-end="url(#mo)"/>')
o.append(T(340,30,"action a  (move up)",11.5,ORA,"middle","800"))
o.append(f'<path d="M535,152 C535,200 145,200 145,154" fill="none" stroke="{TEAL}" stroke-width="2.2" marker-end="url(#mt)"/>')
o.append(T(340,212,"new state s′  and  reward r  (−1, or +10 at the basket)",11.5,TEAL,"middle","800"))
o.append(T(340,112,"repeat until the episode ends",10.5,MUT,"middle","700"))
R['LOOP']="\n    ".join(o)
# ---------- DISCOUNT ----------
o=[DEF]
ox,oy,W,H=70,20,560,140
o.append(f'<line x1="{ox}" y1="{oy+H}" x2="{ox+W}" y2="{oy+H}" stroke="{INK}" stroke-width="1.2"/>')
for g in (2.5,5,7.5,10):
    y=oy+H-g/10*H;o.append(f'<line x1="{ox}" y1="{f(y)}" x2="{ox+W}" y2="{f(y)}" stroke="#e5e7eb"/>');o.append(T(ox-6,y+3.5,f"{g:g}",9.5,MUT,"end"))
for t in range(1,13):
    v=10*0.9**(t-1);bw=30;x=ox+(t-1)*46+10;h=v/10*H
    o.append(f'<rect x="{x}" y="{f(oy+H-h)}" width="{bw}" height="{f(h)}" fill="{ORA}" fill-opacity="{0.9-0.04*t:.2f}"/>')
    o.append(T(x+bw/2,oy+H-h-4,f"{v:.1f}",9.5,INK,"middle","700"))
    o.append(T(x+bw/2,oy+H+14,str(t),9.5,MUT,"middle"))
o.append(T(ox+W/2,oy+H+32,"steps until a reward of 10 arrives",10.5,INK,"middle"))
o.append(T(ox-34,oy+H/2,"worth today",10.5,INK,"middle",extra=f' transform="rotate(-90 {ox-34} {oy+H/2})"'))
R['DISCOUNT']="\n    ".join(o)
# ---------- BANDIT ----------
probs=[0.3,0.5,0.7];NR=400;NS=300
def run(eps,seed):
    rnd=random.Random(seed);Qv=[0.0]*3;N=[0]*3;rew=[]
    for t in range(NS):
        if rnd.random()<eps: a=rnd.randrange(3)
        else:
            m=max(Qv);a=rnd.choice([i for i in range(3) if Qv[i]==m])
        r=1 if rnd.random()<probs[a] else 0
        N[a]+=1;Qv[a]+=(r-Qv[a])/N[a];rew.append(r)
    return rew
o=[DEF]
ox,oy,W,H=70,20,460,180
yr=(0.3,0.75)
P=lambda t,v:(ox+t/NS*W, oy+H-(v-yr[0])/(yr[1]-yr[0])*H)
o.append(f'<rect x="{ox}" y="{oy}" width="{W}" height="{H}" fill="{BG}" stroke="{INK}" stroke-width="1.2"/>')
for v in (0.3,0.4,0.5,0.6,0.7):
    _,y=P(0,v);o.append(f'<line x1="{ox}" y1="{f(y)}" x2="{ox+W}" y2="{f(y)}" stroke="#e5e7eb"/>');o.append(T(ox-6,y+3.5,f"{v:.1f}",9.5,MUT,"end"))
_,y=P(0,0.7);o.append(f'<line x1="{ox}" y1="{f(y)}" x2="{ox+W}" y2="{f(y)}" stroke="{TEAL}" stroke-dasharray="5 4"/>')
o.append(T(ox+W-6,y-5,"best possible: always C (0.7)",9.5,TEAL,"end","700"))
finals={}
for eps,col,lab in ((0,RED,"ε = 0 (always exploit)"),(0.1,BLUE,"ε = 0.1")):
    tot=[0.0]*NS
    for sd in range(NR):
        for t,r in enumerate(run(eps,sd)): tot[t]+=r/NR
    sm=[sum(tot[max(0,t-9):t+1])/len(tot[max(0,t-9):t+1]) for t in range(NS)]
    finals[eps]=sum(tot[-50:])/50
    o.append('<path d="M'+" L".join(f"{f(P(t,v)[0])},{f(P(t,v)[1])}" for t,v in enumerate(sm))+f'" fill="none" stroke="{col}" stroke-width="2.2"/>')
for t in (0,100,200,300):
    x,_=P(t,yr[0]);o.append(T(x,oy+H+14,str(t),9.5,MUT,"middle"))
o.append(T(ox+W/2,oy+H+32,"week",10.5,INK,"middle"))
o.append(T(ox-34,oy+H/2,"average reward",10.5,INK,"middle",extra=f' transform="rotate(-90 {ox-34} {oy+H/2})"'))
lx=ox+W+16
o.append(f'<line x1="{lx}" y1="70" x2="{lx+20}" y2="70" stroke="{BLUE}" stroke-width="2.2"/>');o.append(T(lx+26,74,"ε = 0.1",10.5,INK))
o.append(T(lx+26,88,f"late: {finals[0.1]:.2f}",9.5,MUT))
o.append(f'<line x1="{lx}" y1="114" x2="{lx+20}" y2="114" stroke="{RED}" stroke-width="2.2"/>');o.append(T(lx+26,118,"ε = 0",10.5,INK))
o.append(T(lx+26,132,"(always exploit)",9.5,MUT));o.append(T(lx+26,146,f"late: {finals[0]:.2f}",9.5,MUT))
assert finals[0.1]>finals[0],finals
R['BANDIT']="\n    ".join(o);R['BRUNS']=f"{NR}"
# ---------- AGENT ----------
o=[DEF]
o.append(rbox(20,85,110,56,"#fff7e6",ORA));lines(o,75,108,["goal from","the user"],10.5,"#9a5b00",weight="800")
o.append(arrow(132,113,168,113))
o.append(rbox(170,70,150,86,LBL,BLUE,14));lines(o,245,102,["language model","reasons: what next?"],11,BLUE,weight="800",lh=18)
o.append(f'<path d="M322,95 L420,60" fill="none" stroke="{BLUE}" stroke-width="1.8" marker-end="url(#mb)"/>')
o.append(T(352,64,"tool call",10,BLUE,"middle","700"))
o.append(rbox(422,24,150,66,"#ecfdf5",TEAL));lines(o,497,46,["tools","check_stock · place_order","search · run code"],9.5,TEAL,weight="700",lh=14)
o.append(f'<path d="M497,92 L497,120 L330,130" fill="none" stroke="{TEAL}" stroke-width="1.8" marker-end="url(#mt)"/>')
o.append(T(430,135,"result (observation)",10,TEAL,"middle","700"))
o.append(rbox(470,160,190,52,"#fde8e8",RED));lines(o,565,181,["human approval for","irreversible actions"],10,RED,weight="800")
o.append(f'<path d="M572,57 L640,57 L640,158" fill="none" stroke="{RED}" stroke-width="1.6" stroke-dasharray="5 3" marker-end="url(#ma)"/>')
o.append(arrow(245,158,245,186,"mb",BLUE,1.8))
o.append(rbox(170,188,150,34,"#ffffff","#c9d3e3"));o.append(T(245,210,"final answer",10.5,INK,"middle","800"))
R['AGENT']="\n    ".join(o)
# ---------- GRID ----------
Q,totals=ql.train()
o=[DEF]
c=54;gx,gy=30,20
arrows={"up":(0,-1),"down":(0,1),"left":(-1,0),"right":(1,0)}
pol={};path=[ql.START];st=ql.START
for r in range(4):
    for cc in range(4):
        pol[(r,cc)]=max(ql.MOVES,key=lambda m:Q[((r,cc),m)])
while st!=ql.BASKET and len(path)<20:
    st,_,_=ql.step(st,pol[st]);path.append(st)
for r in range(4):
    for cc in range(4):
        x=gx+cc*c;y=gy+r*c;cell=(r,cc)
        fill="#ecfdf5" if cell in path else "#ffffff"
        if cell==ql.BASKET: fill="#fff7e6"
        if cell in ql.POND: fill="#dbeafe"
        o.append(f'<rect x="{x}" y="{y}" width="{c}" height="{c}" fill="{fill}" stroke="#9aa3b2" stroke-width="1"/>')
        if cell==ql.BASKET:
            lines(o,x+c/2,y+c/2-2,["basket","+10"],10,"#9a5b00",weight="800",lh=13)
        elif cell in ql.POND:
            lines(o,x+c/2,y+c/2-2,["pond","−10"],10,BLUE,weight="800",lh=13)
        else:
            a=pol[cell];dx,dy=arrows[a];cx_,cy_=x+c/2,y+c/2-6
            col=TEAL if cell in path else MUT
            o.append(arrow(cx_-dx*11,cy_-dy*11,cx_+dx*11,cy_+dy*11,"mt" if cell in path else "ma",col,2.2))
            o.append(T(x+c/2,y+c-7,f"{Q[(cell,a)]:.1f}",9,col,"middle","700"))
        if cell==ql.START: o.append(T(x+4,y+11,"start",8.5,TEAL,"start","800"))
assert len(path)==7,path
# curve
ox,oy,W,H=310,20,320,200
yr=(-25,8)
P=lambda t,v:(ox+t/len(totals)*W, oy+H-(v-yr[0])/(yr[1]-yr[0])*H)
o.append(f'<rect x="{ox}" y="{oy}" width="{W}" height="{H}" fill="{BG}" stroke="{INK}" stroke-width="1.2"/>')
for v in (-20,-10,0,5):
    _,y=P(0,v);o.append(f'<line x1="{ox}" y1="{f(y)}" x2="{ox+W}" y2="{f(y)}" stroke="{TEAL if v==5 else "#e5e7eb"}"{" stroke-dasharray=\"5 4\"" if v==5 else ""}/>');o.append(T(ox-6,y+3.5,str(v),9.5,MUT,"end"))
sm=[sum(totals[max(0,t-9):t+1])/len(totals[max(0,t-9):t+1]) for t in range(len(totals))]
o.append('<path d="M'+" L".join(f"{f(P(t,v)[0])},{f(P(t,v)[1])}" for t,v in enumerate(sm))+f'" fill="none" stroke="{BLUE}" stroke-width="2.2"/>')
for t in (0,100,200,300):
    x,_=P(t,0);o.append(T(x,oy+H+14,str(t),9.5,MUT,"middle"))
o.append(T(ox+W/2,oy+H+30,"episode",10.5,INK,"middle"))
o.append(T(ox+W-6,P(0,5)[1]-5,"best possible: 5",9.5,TEAL,"end","700"))
o.append(T(ox-30,oy+H/2,"total reward",10.5,INK,"middle",extra=f' transform="rotate(-90 {ox-30} {oy+H/2})"'))
R['GRID']="\n    ".join(o)
# ---------- COVER ----------
o=[]
c=50;gx,gy=100,40
for r in range(4):
    for cc in range(4):
        cell=(r,cc);fill="#ffffff";op=0.14
        if cell in ql.POND: fill="#93c5fd";op=0.55
        if cell==ql.BASKET: fill="#fb923c";op=1
        if cell in path and cell not in (ql.BASKET,): op=0.32
        o.append(f'<rect x="{gx+cc*c+2}" y="{gy+r*c+2}" width="{c-4}" height="{c-4}" rx="8" fill="{fill}" fill-opacity="{op}"/>')
pts=[(gx+cc*c+c/2,gy+r*c+c/2) for r,cc in path]
o.append('<path d="M'+" L".join(f"{f(x)},{f(y)}" for x,y in pts)+'" fill="none" stroke="#ffffff" stroke-width="4" stroke-linejoin="round" stroke-dasharray="2 9" stroke-linecap="round"/>')
x,y=pts[0];o.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="12" fill="#ffffff"/>')
R['COVERART']="\n    ".join(o)
# ---------- CODE ----------
ls=[]
for ln in open(fp).read().rstrip().split('\n'):
    e=html.escape(ln)
    if ln.lstrip().startswith('#') or '  # ' in ln:
        i=e.index('#'); e=e[:i]+'<span class="c">'+e[i:]+'</span>'
    ls.append(e)
R['CODE']="\n".join(ls)
R['OUTPUT']=html.escape(subprocess.run([sys.executable,'-I',fp],capture_output=True,text=True,check=True).stdout.rstrip())
for k,v in R.items():
    assert '{{'+k+'}}' in s,k; s=s.replace('{{'+k+'}}',v)
assert '{{' not in s
open(out,'w').write(s);print('ok',finals,path)
