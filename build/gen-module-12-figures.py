import math,sys,os,html,subprocess,random,io,contextlib,importlib.util
sys.dont_write_bytecode=True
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
DEF=f'<defs>{ARR("ma",MUT)}{ARR("mo",ORA)}{ARR("mt",TEAL)}{ARR("mb",BLUE)}{ARR("mr",RED)}</defs>'
d=os.path.dirname(os.path.abspath(src));fp=os.path.join(d,'fairness_audit.py')
spec=importlib.util.spec_from_file_location("fa",fp);fa=importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(fa)
# ---------- BIASPIPE ----------
o=[DEF]
stages=[("The world","historical bias","past injustice in","the records"),
        ("Collecting data","representation","some groups rare","or missing"),
        ("Labelling","label bias","labels reflect","human judgement"),
        ("Training and testing","evaluation bias","one average score","hides weak groups"),
        ("Using the model","feedback loop","its decisions shape","future data")]
bw,gap=118,13;x0=(680-(5*bw+4*gap))/2
for i,(st,b,l1,l2) in enumerate(stages):
    x=x0+i*(bw+gap)
    o.append(rbox(x,30,bw,44,LBL,BLUE,10));o.append(T(x+bw/2,57,st,10.5,BLUE,"middle","800"))
    if i<4: o.append(arrow(x+bw+1,52,x+bw+gap-1,52,"mb",BLUE,1.6))
    o.append(f'<line x1="{f(x+bw/2)}" y1="76" x2="{f(x+bw/2)}" y2="96" stroke="{ORA}" stroke-width="1.4" stroke-dasharray="3 3"/>')
    o.append(rbox(x+4,98,bw-8,62,"#fff7e6",ORA,8,1.3))
    o.append(T(x+bw/2,117,b,10,"#9a5b00","middle","800"))
    lines(o,x+bw/2,133,[l1,l2],9.2,INK,lh=13)
xl=x0+4*(bw+gap)+bw/2;xf=x0+bw/2
o.append(f'<path d="M{f(xl)},162 L{f(xl)},196 L{f(xf)},196 L{f(xf)},164" fill="none" stroke="{RED}" stroke-width="1.8" stroke-dasharray="6 4" marker-end="url(#mr)"/>')
o.append(T(340,214,"decisions become the next training data (e.g. only approved applicants get a repayment record)",9.8,RED,"middle","700"))
R['BIASPIPE']="\n    ".join(o)
# ---------- FAIR ----------
A,B=fa.rates("A"),fa.rates("B")
o=[DEF]
ox,oy,W,H=70,20,460,160
o.append(f'<line x1="{ox}" y1="{oy+H}" x2="{ox+W}" y2="{oy+H}" stroke="{INK}" stroke-width="1.2"/>')
for v in (0.25,0.5,0.75,1.0):
    y=oy+H-v*H;o.append(f'<line x1="{ox}" y1="{f(y)}" x2="{ox+W}" y2="{f(y)}" stroke="#e5e7eb"/>');o.append(T(ox-6,y+3.5,f"{v:.0%}",9.5,MUT,"end"))
o.append(T(ox-6,oy+H+3.5,"0%",9.5,MUT,"end"))
names=list(A);gw=W/3
for i,n in enumerate(names):
    cx=ox+gw*i+gw/2
    for j,(g,col) in enumerate(((A,BLUE),(B,ORA))):
        v=g[n];x=cx-46+j*48;h=v*H
        o.append(f'<rect x="{f(x)}" y="{f(oy+H-h)}" width="44" height="{f(h)}" fill="{col}" fill-opacity="0.85"/>')
        o.append(T(x+22,oy+H-h-5,f"{v:.0%}",10,INK,"middle","800"))
    o.append(T(cx,oy+H+16,n,10.5,INK,"middle","700"))
o.append(T(ox+gw*0.5,oy+H+30,"(demographic parity)",9.2,MUT,"middle"))
o.append(T(ox+gw*1.5,oy+H+30,"(equal opportunity)",9.2,MUT,"middle"))
o.append(T(ox+gw*2.5,oy+H+30,"(predictive parity)",9.2,MUT,"middle"))
lx=ox+W+22
o.append(f'<rect x="{lx}" y="60" width="16" height="12" fill="{BLUE}" fill-opacity="0.85"/>');o.append(T(lx+22,70,"group A",10.5,INK))
o.append(f'<rect x="{lx}" y="84" width="16" height="12" fill="{ORA}" fill-opacity="0.85"/>');o.append(T(lx+22,94,"group B",10.5,INK))
o.append(T(lx,124,"ratio B/A of",9.5,MUT));o.append(T(lx,138,f"selection: {B[names[0]]/A[names[0]]:.2f}",9.5,RED,weight="800"))
assert abs(A[names[0]]-0.4)<1e-9 and abs(B[names[1]]-0.36)<1e-9
R['FAIR']="\n    ".join(o)
# ---------- IMPORTANCE ----------
fr=[(1.5,.20,0),(1.38,.31,0),(2.1,.47,0),(1.7,.55,0),(1.45,.62,0),(2.0,.90,1),(1.6,.85,1),(2.05,.88,1),(2.3,.45,1),(2.2,.70,1)]
pred=lambda w,c:1 if (-w+10*c-3.5)>=0 else 0
acc=lambda rows:sum(pred(w,c)==y for w,c,y in rows)/len(rows)
base=acc(fr);assert abs(base-0.7)<1e-9
rnd=random.Random(0);NSH=5000;sw=sc=0
for _ in range(NSH):
    ws=[r[0] for r in fr];rnd.shuffle(ws);sw+=acc([(ws[i],r[1],r[2]) for i,r in enumerate(fr)])
    cs=[r[1] for r in fr];rnd.shuffle(cs);sc+=acc([(r[0],cs[i],r[2]) for i,r in enumerate(fr)])
aw,ac=sw/NSH,sc/NSH
assert ac<0.55 and aw>=0.68,(aw,ac)
o=[DEF]
ox,oy,W=200,30,380
X=lambda v:ox+v*W
for v in (0,0.25,0.5,0.75,1.0):
    o.append(f'<line x1="{f(X(v))}" y1="{oy-6}" x2="{f(X(v))}" y2="{oy+120}" stroke="#e5e7eb"/>');o.append(T(X(v),oy+136,f"{v:.2f}",9.5,MUT,"middle"))
o.append(T(X(0.5),oy+156,"accuracy on the 10 test fruits",10.5,INK,"middle"))
rows=[("no shuffling (baseline)",base,BLUE),("shuffle weight",aw,TEAL),("shuffle colour",ac,ORA)]
for k,(lab,v,col) in enumerate(rows):
    y=oy+k*40
    o.append(T(ox-10,y+19,lab,10.5,INK,"end","700"))
    o.append(f'<rect x="{ox}" y="{y}" width="{f(v*W)}" height="26" fill="{col}" fill-opacity="0.85"/>')
    o.append(T(X(v)+6,y+18,f"{v:.2f}",10.5,INK,"start","800"))
o.append(f'<line x1="{f(X(base))}" y1="{oy-10}" x2="{f(X(base))}" y2="{oy+122}" stroke="{BLUE}" stroke-dasharray="5 4" stroke-width="1.3"/>')
R['IMPORTANCE']="\n    ".join(o)
R['NSHUF']=f"{NSH:,}";R['ACC_C']=f"{ac:.2f}";R['DROP_C']=f"{base-ac:.2f}"
# ---------- PYRAMID ----------
o=[DEF]
tiers=[("Unacceptable risk","banned","social scoring · manipulation · emotion recognition at work",RED,"#fde8e8"),
       ("High risk","strict duties","hiring · credit · education · medical devices · police",ORA,"#fff1e6"),
       ("Limited risk","transparency","chatbots must say so · deepfakes must be labelled","#b7791f","#fef9e7"),
       ("Minimal risk","no new duties","spam filters · games · our fruit sorter",TEAL,"#ecfdf5")]
cx=170;top=14;th=58;half_top=26;half_bot=160
for i,(n,dut,ex,col,bg) in enumerate(tiers):
    y1=top+i*th;y2=y1+th-4
    w1=half_top+(half_bot-half_top)*i/4;w2=half_top+(half_bot-half_top)*(i+1)/4
    o.append(f'<path d="M{f(cx-w1)},{f(y1)} L{f(cx+w1)},{f(y1)} L{f(cx+w2)},{f(y2)} L{f(cx-w2)},{f(y2)} Z" fill="{bg}" stroke="{col}" stroke-width="1.6"/>')
    o.append(T(cx,y1+th/2+2,dut,10.5 if i==0 else 12,col,"middle","800"))
    o.append(f'<line x1="{f(cx+w2+6)}" y1="{f(y1+th/2-2)}" x2="352" y2="{f(y1+th/2-2)}" stroke="{col}" stroke-width="1" stroke-dasharray="3 3"/>')
    o.append(T(358,y1+th/2-6,n,12.5,col,"start","800"))
    o.append(T(358,y1+th/2+11,ex,10.6,INK))
R['PYRAMID']="\n    ".join(o)
# ---------- TIMELINE ----------
o=[DEF]
import datetime as dt
d0=dt.date(2024,6,1);d1=dt.date(2028,12,1);x0,x1=40,640;yl=125
X=lambda d:x0+(d-d0).days/(d1-d0).days*(x1-x0)
o.append(f'<line x1="{x0}" y1="{yl}" x2="{x1}" y2="{yl}" stroke="{INK}" stroke-width="2"/>')
for yr in range(2025,2029):
    x=X(dt.date(yr,1,1));o.append(f'<line x1="{f(x)}" y1="18" x2="{f(x)}" y2="{yl}" stroke="#d6dbe4" stroke-dasharray="3 4"/>');o.append(T(x,12,str(yr),10.5,MUT,"middle","800"))
today=dt.date(2026,12,13);xt=X(today)
o.append(f'<rect x="{f(x0)}" y="{yl-3}" width="{f(xt-x0)}" height="6" fill="{TEAL}" fill-opacity="0.5"/>')
ev=[(dt.date(2024,8,1),"1 Aug 2024",["in force"],-1,1,BLUE),
    (dt.date(2025,2,2),"2 Feb 2025",["bans +","AI literacy"],1,1,RED),
    (dt.date(2025,8,2),"2 Aug 2025",["general-purpose","AI models"],-1,2,BLUE),
    (dt.date(2026,8,2),"2 Aug 2026",["transparency:","chatbots, labels"],-1,1,BLUE),
    (dt.date(2026,12,2),"2 Dec 2026",["new bans: fake","intimate images"],1,2,RED),
    (dt.date(2027,12,2),"2 Dec 2027",["high risk","(hiring, credit…)"],-1,1,ORA),
    (dt.date(2028,8,2),"2 Aug 2028",["high risk in","products"],1,1,ORA)]
for dd,lab,txt,side,lvl,col in ev:
    x=X(dd);o.append(f'<circle cx="{f(x)}" cy="{yl}" r="5" fill="{col}"/>')
    if side<0:
        yt=yl-20-(lvl-1)*44;o.append(f'<line x1="{f(x)}" y1="{yl-6}" x2="{f(x)}" y2="{yt+4}" stroke="{col}" stroke-width="1"/>')
        o.append(T(x,yt-28,lab,10.5,col,"middle","800"));lines(o,x,yt-14,txt,10,INK,lh=12.5)
    else:
        yt=yl+50+(lvl-1)*42;o.append(f'<line x1="{f(x)}" y1="{yl+6}" x2="{f(x)}" y2="{yt-12}" stroke="{col}" stroke-width="1"/>')
        o.append(T(x,yt,lab,10.5,col,"middle","800"));lines(o,x,yt+14,txt,10,INK,lh=12.5)
R['TIMELINE']="\n    ".join(o)
# ---------- LIFECYCLE ----------
o=[DEF]
steps=[("1 · Problem","users, goal, metric","who could be harmed?"),
       ("2 · Data","collect, clean, split","consent, licence, bias"),
       ("3 · Baseline","simplest model","is AI even needed?"),
       ("4 · Model","train and tune","fairness constraints"),
       ("5 · Evaluate","test set, errors","metrics per group"),
       ("6 · Deploy","release, document","model card, oversight"),
       ("7 · Monitor","drift, complaints","audit, retrain or stop")]
cx,cy,rx,ry=340,147,245,112;n=len(steps);pts=[]
for i in range(n):
    a=-math.pi/2+2*math.pi*i/n;pts.append((cx+rx*math.cos(a),cy+ry*math.sin(a)))
for i in range(n):
    a1=-math.pi/2+2*math.pi*(i+0.32)/n;a2=-math.pi/2+2*math.pi*(i+0.68)/n
    p1=(cx+rx*math.cos(a1),cy+ry*math.sin(a1));p2=(cx+rx*math.cos(a2),cy+ry*math.sin(a2))
    col=RED if i==n-1 else MUT
    o.append(f'<path d="M{f(p1[0])},{f(p1[1])} A{rx},{ry} 0 0 1 {f(p2[0])},{f(p2[1])}" fill="none" stroke="{col}" stroke-width="1.8" marker-end="url(#{"mr" if i==n-1 else "ma"})"/>')
bw,bh=150,60
for (t,l1,l2),(x,y) in zip(steps,pts):
    o.append(rbox(x-bw/2,y-bh/2,bw,bh,LBL,BLUE,10))
    o.append(T(x,y-11,t,12,BLUE,"middle","800"));o.append(T(x,y+5,l1,10.5,INK,"middle"))
    o.append(T(x,y+21,l2,10.5,ORA,"middle","700"))
lines(o,cx,cy-4,["each version","learns from","the last"],10.5,MUT,weight="700",lh=15)
R['LIFECYCLE']="\n    ".join(o)
# ---------- COVER ----------
o=[]
W_="#ffffff"
o.append(f'<line x1="200" y1="40" x2="200" y2="220" stroke="{W_}" stroke-width="5" stroke-linecap="round" stroke-opacity="0.9"/>')
o.append(f'<path d="M150,228 L250,228" stroke="{W_}" stroke-width="7" stroke-linecap="round" stroke-opacity="0.9"/>')
o.append(f'<circle cx="200" cy="40" r="9" fill="#fb923c"/>')
o.append(f'<line x1="80" y1="70" x2="320" y2="70" stroke="{W_}" stroke-width="5" stroke-linecap="round" stroke-opacity="0.9"/>')
for x,col in ((80,"#93c5fd"),(320,"#fb923c")):
    o.append(f'<path d="M{x},70 L{x-38},140 M{x},70 L{x+38},140" stroke="{W_}" stroke-width="1.6" stroke-opacity="0.7"/>')
    o.append(f'<path d="M{x-46},140 Q{x},178 {x+46},140 Z" fill="{col}" fill-opacity="0.85"/>')
for k in range(3):
    o.append(f'<circle cx="{62+k*18}" cy="130" r="8" fill="#ffffff" fill-opacity="0.9"/>')
    o.append(f'<circle cx="{302+k*18}" cy="130" r="8" fill="#ffffff" fill-opacity="0.9"/>')
R['COVERART']="\n    ".join(o)
# ---------- RECAP ----------
rec=[("What Is Artificial Intelligence?","Tell AI, ML and deep learning apart; frame a problem as learning from data."),
     ("The Maths You Really Need","Use vectors, derivatives and probability as the language of models."),
     ("Data: The Fuel of AI","Clean, scale and split data, and avoid leakage."),
     ("Your First Models","Fit linear and logistic regression and read a confusion matrix."),
     ("How Machines Learn","Train with gradient descent, Adam and early stopping."),
     ("The Classic ML Toolbox","Choose between k-NN, trees, forests, boosting and clustering."),
     ("Neural Networks","Compute a forward pass and backpropagation by hand."),
     ("Seeing and Hearing","Explain convolution, CNNs and spectrograms."),
     ("Language and Sequences","Follow tokens, embeddings and attention into a Transformer."),
     ("Large Language Models","Explain pre-training, RLHF, prompting and RAG."),
     ("Agents and Reinforcement Learning","Run Q-learning and design safe tool-using agents."),
     ("Responsible AI and Your Project","Audit fairness, explain, protect privacy, follow the law, ship a project.")]
R['RECAP']="\n  ".join(f'<tr><td>{i+1}</td><td><b>{t}</b></td><td>{dsc}</td></tr>' for i,(t,dsc) in enumerate(rec))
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
open(out,'w').write(s);print('ok',base,aw,ac)
