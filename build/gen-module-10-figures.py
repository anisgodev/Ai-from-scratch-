import math,sys,os,html,subprocess
src,out=sys.argv[1],sys.argv[2]
s=open(src).read()
f=lambda v:f"{v:.1f}"
R={}
INK="#1b2333";MUT="#5b6577";BLUE="#1e3a8a";TEAL="#0f766e";ORA="#ea580c";BG="#f6f8fb";LBL="#eef2ff";PUR="#6d28d9"
def T(x,y,t,size=10.5,fill=INK,anchor="start",weight=None,extra=""):
    w=f' font-weight="{weight}"' if weight else ''
    return f'<text x="{f(x)}" y="{f(y)}" font-size="{size}" fill="{fill}" text-anchor="{anchor}"{w}{extra}>{t}</text>'
ARR=lambda i,col:f'<marker id="{i}" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 Z" fill="{col}"/></marker>'
def arrow(x1,y1,x2,y2,mk="ma",col=MUT,w=1.8):
    return f'<line x1="{f(x1)}" y1="{f(y1)}" x2="{f(x2)}" y2="{f(y2)}" stroke="{col}" stroke-width="{w}" marker-end="url(#{mk})"/>'
def rbox(x,y,w,h,fill,stroke,rx=10,sw=1.6,dash=None):
    d=f' stroke-dasharray="{dash}"' if dash else ''
    return f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>'
def lines(o,x,y,ts,size=10,fill=INK,anchor="middle",weight=None,lh=14):
    for k,t in enumerate(ts): o.append(T(x,y+k*lh,t,size,fill,anchor,weight))
DEF=f'<defs>{ARR("ma",MUT)}{ARR("mo",ORA)}{ARR("mt",TEAL)}</defs>'
# ---------- PIPE ----------
o=[DEF]
st=[("1 · Pre-training",BLUE,LBL,["trillions of tokens","of web, books, code"],"→ knowledge, skills","weeks–months, huge cost"),
    ("2 · Instruction tuning",TEAL,"#ecfdf5",["thousands of","instruction + answer pairs"],"→ assistant format","hours–days"),
    ("3 · Human feedback",ORA,"#fff7e6",["people compare","pairs of answers"],"→ preferred answers","days")]
for k,(t,c,fill,body,res,cost) in enumerate(st):
    x=20+k*225
    o.append(rbox(x,30,195,118,fill,c))
    o.append(T(x+97,54,t,12.5,c,"middle","800"))
    lines(o,x+97,78,body,10.5,INK)
    o.append(T(x+97,120,res,11,c,"middle","800"))
    o.append(T(x+97,138,cost,9.5,MUT,"middle"))
    if k<2: o.append(arrow(x+198,89,x+222,89))
o.append(T(20,178,"base model",10.5,BLUE,"start","700"));o.append(T(117,178,"→ continues any text",10,MUT,"middle"))
o.append(T(660,178,"assistant",10.5,ORA,"end","700"))
o.append(f'<line x1="20" y1="162" x2="660" y2="162" stroke="#c9d3e3" stroke-width="1"/>')
R['PIPE']="\n    ".join(o)
# ---------- SCALE ----------
o=[DEF]
ox,oy,W,H=80,20,440,190
lc=(17,25);ll=(math.log10(1.7),math.log10(6))
P=lambda c,L:(ox+(math.log10(c)-lc[0])/(lc[1]-lc[0])*W, oy+H-(math.log10(L)-ll[0])/(ll[1]-ll[0])*H)
o.append(f'<rect x="{ox}" y="{oy}" width="{W}" height="{H}" fill="{BG}" stroke="{INK}" stroke-width="1.2"/>')
o.append(f'<clipPath id="sc"><rect x="{ox}" y="{oy}" width="{W}" height="{H}"/></clipPath>')
env=lambda c:1.7+ 0 if False else None
# loss for model of size n (log10 params) at compute c: L = E + A/N^a + B/D^b with D = c/(6N)
E,A,B,a,b=1.69,406.4,410.7,0.34,0.28
def loss(N,c):
    D=c/(6*N);return E+A/N**a+B/D**b
best=[]
for lg in [i/20 for i in range(17*20,25*20+1)]:
    c=10**lg;best.append((c,min(loss(10**n,c) for n in [x/10 for x in range(70,120)])))
for n in (7.5,8.5,9.5,10.5,11.5):
    N=10**n;pts=[]
    for lg in [i/20 for i in range(17*20,25*20+1)]:
        c=10**lg;D=c/(6*N)
        if D<N*0.5: continue
        pts.append(P(c,loss(N,c)))
    o.append(f'<path clip-path="url(#sc)" d="M'+" L".join(f"{f(x)},{f(y)}" for x,y in pts)+'" fill="none" stroke="#9aa3b2" stroke-width="1.6"/>')
    x,y=pts[-1] if pts[-1][0]<ox+W else pts[-1]
o.append('<path clip-path="url(#sc)" d="M'+" L".join(f"{f(P(c,L)[0])},{f(P(c,L)[1])}" for c,L in best)+f'" fill="none" stroke="{ORA}" stroke-width="2.8" stroke-dasharray="7 4"/>')
for lg in range(17,26,2):
    x,_=P(10**lg,2);o.append(T(x,oy+H+14,f"10<tspan dy='-5' font-size='7.5'>{lg}</tspan>",9.5,MUT,"middle"))
for L in (2,3,4,5):
    _,y=P(1e17,L);o.append(T(ox-6,y+3.5,str(L),9.5,MUT,"end"))
o.append(T(ox+W/2,oy+H+32,"training compute (operations, log scale)",10.5,INK,"middle"))
o.append(T(ox-36,oy+H/2,"loss (log scale)",10.5,INK,"middle",extra=f' transform="rotate(-90 {ox-36} {oy+H/2})"'))
lx=ox+W+18
o.append(f'<line x1="{lx}" y1="60" x2="{lx+22}" y2="60" stroke="#9aa3b2" stroke-width="1.6"/>');o.append(T(lx+28,64,"one model size",10,INK))
o.append(T(lx+28,78,"(small → large)",9.5,MUT))
o.append(f'<line x1="{lx}" y1="100" x2="{lx+22}" y2="100" stroke="{ORA}" stroke-width="2.8" stroke-dasharray="7 4"/>');o.append(T(lx+28,104,"best loss for",10,INK));o.append(T(lx+28,118,"each budget",10,INK))
R['SCALE']="\n    ".join(o)
# ---------- RLHF ----------
o=[DEF]
o.append(rbox(20,30,130,60,LBL,BLUE));lines(o,85,55,["language","model"],11.5,BLUE,weight="800")
o.append(rbox(200,18,150,84,"#ffffff","#c9d3e3"))
o.append(T(275,36,"answers to one prompt",10,MUT,"middle","700"))
for k,(lab,y) in enumerate((("A",50),("B",70),("C",90))):
    o.append(rbox(212,y-12,126,16,"#f8fafc","#d6dce8",4,1));o.append(T(220,y,f"answer {lab}",9.5,INK))
o.append(arrow(152,60,197,60))
o.append(rbox(400,30,120,60,"#fff7e6",ORA));lines(o,460,52,["people rank","B &gt; A &gt; C"],11,"#9a5b00",weight="800")
o.append(arrow(352,60,397,60))
o.append(rbox(400,140,120,60,"#ecfdf5",TEAL));lines(o,460,164,["reward","model"],11.5,TEAL,weight="800")
o.append(arrow(460,92,460,137,"mo",ORA))
o.append(T(470,118,"trains",9.5,ORA,"start","700"))
o.append(rbox(200,140,150,60,"#ffffff","#c9d3e3"));lines(o,275,164,["new answer","→ score 0.83"],10.5,INK,weight="700")
o.append(arrow(397,170,353,170,"mt",TEAL));o.append(T(375,162,"scores",9.5,TEAL,"middle","700"))
o.append(f'<path d="M198,170 L85,170 L85,94" fill="none" stroke="{TEAL}" stroke-width="1.8" marker-end="url(#mt)"/>')
o.append(T(140,188,"update to earn",9.5,TEAL,"middle","700"));o.append(T(140,200,"higher scores",9.5,TEAL,"middle","700"))
o.append(T(560,52,"① collect",10,MUT,"start","700"));o.append(T(560,66,"comparisons",10,MUT))
o.append(T(560,162,"② optimise the",10,MUT,"start","700"));o.append(T(560,176,"language model",10,MUT))
R['RLHF']="\n    ".join(o)
# ---------- LORA ----------
o=[DEF]
o.append(f'<rect x="20" y="30" width="140" height="140" fill="#e5e7eb" stroke="#9aa3b2" stroke-width="1.5"/>')
for k in range(1,7):
    o.append(f'<line x1="{20+k*20}" y1="30" x2="{20+k*20}" y2="170" stroke="#d1d5db"/>');o.append(f'<line x1="20" y1="{30+k*20}" x2="160" y2="{30+k*20}" stroke="#d1d5db"/>')
o.append(T(90,96,"W",22,MUT,"middle","800"));o.append(T(90,116,"frozen",10.5,MUT,"middle","700"))
o.append(T(90,190,"d × d = 16.8 million",10,MUT,"middle","700"))
o.append(T(185,108,"+",24,INK,"middle","800"))
o.append(f'<rect x="215" y="30" width="22" height="140" fill="#fff7e6" stroke="{ORA}" stroke-width="1.8"/>')
o.append(T(226,106,"B",14,ORA,"middle","800"));o.append(T(226,190,"d × r",10,ORA,"middle","700"))
o.append(T(256,108,"×",20,INK,"middle","800"))
o.append(f'<rect x="275" y="89" width="140" height="22" fill="#fff7e6" stroke="{ORA}" stroke-width="1.8"/>')
o.append(T(345,105,"A",14,ORA,"middle","800"));o.append(T(345,135,"r × d",10,ORA,"middle","700"))
o.append(T(440,108,"=",22,INK,"middle","800"))
o.append(f'<rect x="465" y="30" width="140" height="140" fill="#fde8d7" stroke="{ORA}" stroke-width="1.5"/>')
o.append(T(535,96,"W′",22,ORA,"middle","800"));o.append(T(535,116,"adapted",10.5,ORA,"middle","700"))
o.append(T(320,206,"trained: 2 × d × r = 65,536  (r = 8)",10.5,ORA,"middle","800"))
o.append(T(620,60,"",10))
R['LORA']="\n    ".join(o)
# ---------- PROMPT ----------
o=[DEF]
parts=[("ROLE",BLUE,LBL,"You are the customer-service assistant of FreshFruit, a fruit wholesaler."),
       ("CONTEXT",TEAL,"#ecfdf5","Our return policy: damaged fruit can be returned within 7 days."),
       ("TASK",ORA,"#fff7e6","A customer writes that 3 of 20 oranges arrived bruised. Reply to them."),
       ("FORMAT",PUR,"#f1ebfd","Answer in at most 4 sentences, polite, and end with the next step.")]
for k,(lab,c,fill,t) in enumerate(parts):
    y=18+k*52
    o.append(rbox(20,y,640,42,fill,c,8))
    o.append(f'<rect x="20" y="{y}" width="92" height="42" rx="8" fill="{c}"/>')
    o.append(T(66,y+26,lab,11,"#ffffff","middle","800"))
    o.append(T(126,y+26,t,11,INK))
R['PROMPT']="\n    ".join(o)
# ---------- RAG ----------
o=[DEF]
o.append(T(14,22,"Once, in advance",11.5,BLUE,"start","800"))
o.append(rbox(20,34,110,50,LBL,BLUE));lines(o,75,55,["handbook","documents"],10.5,BLUE,weight="700")
o.append(arrow(132,59,168,59))
o.append(rbox(170,34,120,50,"#ffffff","#c9d3e3"))
for k in range(3): o.append(rbox(180+k*36,44,30,30,"#f8fafc","#9aa3b2",3,1))
o.append(T(230,98,"1 · chunk",10,MUT,"middle","700"))
o.append(arrow(292,59,328,59))
o.append(rbox(330,34,110,50,"#ffffff","#c9d3e3"));lines(o,385,55,["[0.2, 0.7, …]","[0.9, 0.1, …]"],9.5,INK)
o.append(T(385,98,"2 · embed",10,MUT,"middle","700"))
o.append(arrow(442,59,478,59))
o.append(f'<ellipse cx="540" cy="44" rx="58" ry="10" fill="{LBL}" stroke="{BLUE}" stroke-width="1.6"/>')
o.append(f'<path d="M482,44 L482,76 A58,10 0 0 0 598,76 L598,44" fill="{LBL}" stroke="{BLUE}" stroke-width="1.6"/>')
o.append(T(540,68,"vector database",10,BLUE,"middle","800"))
o.append(f'<line x1="14" y1="114" x2="666" y2="114" stroke="#d6dce8" stroke-dasharray="5 4"/>')
o.append(T(14,136,"For every question",11.5,ORA,"start","800"))
o.append(rbox(20,148,130,56,"#fff7e6",ORA));lines(o,85,170,["“What temperature","for oranges?”"],10,"#9a5b00",weight="700")
o.append(arrow(152,176,188,176,"mo",ORA))
o.append(rbox(190,148,100,56,"#ffffff","#c9d3e3"));lines(o,240,172,["embed the","question"],10,INK)
o.append(arrow(292,176,328,176,"mo",ORA))
o.append(rbox(330,148,120,56,"#ffffff","#c9d3e3"));lines(o,390,166,["3 · retrieve the","closest chunks","(cosine similarity)"],9.5,INK,lh=13)
o.append(f'<path d="M540,88 L540,120 L400,120 L400,146" fill="none" stroke="{BLUE}" stroke-width="1.6" marker-end="url(#ma)"/>')
o.append(arrow(452,176,488,176,"mo",ORA))
o.append(rbox(490,148,170,56,"#ecfdf5",TEAL));lines(o,575,168,["4 · prompt = question","+ chunks → LLM"],10,TEAL,weight="700")
o.append(arrow(575,206,575,228,"mt",TEAL))
o.append(T(575,246,"grounded answer + source",10.5,TEAL,"middle","800"))
R['RAG']="\n    ".join(o)
# ---------- COVER ----------
o=[]
o.append('<rect x="40" y="40" width="240" height="56" rx="16" fill="#ffffff" fill-opacity="0.92"/>')
o.append('<path d="M70,96 L62,114 L92,96 Z" fill="#ffffff" fill-opacity="0.92"/>')
o.append(T(60,63,"How should we",13,"#1e3a8a","start","700"));o.append(T(60,82,"store oranges?",13,"#1e3a8a","start","700"))
o.append('<rect x="120" y="130" width="250" height="78" rx="16" fill="#fb923c"/>')
o.append('<path d="M330,208 L344,226 L312,208 Z" fill="#fb923c"/>')
o.append(T(140,155,"Not below 5 °C, or the",13,"#ffffff","start","700"))
o.append(T(140,174,"peel gets damaged.",13,"#ffffff","start","700"))
o.append(T(140,195,"Source: handbook, p. 4",10.5,"#ffffff","start"))
R['COVERART']="\n    ".join(o)
# ---------- CODE ----------
d=os.path.dirname(os.path.abspath(out));fp=os.path.join(d,'rag_demo.py')
ls=[]
for ln in open(fp).read().rstrip().split('\n'):
    e=html.escape(ln)
    st_=ln.lstrip()
    if st_.startswith('#') or '  # ' in ln:
        i=e.index('#'); e=e[:i]+'<span class="c">'+e[i:]+'</span>'
    ls.append(e)
R['CODE']="\n".join(ls)
R['OUTPUT']=html.escape(subprocess.run([sys.executable,'-I',fp],capture_output=True,text=True,check=True).stdout.rstrip())
for k,v in R.items():
    assert '{{'+k+'}}' in s,k; s=s.replace('{{'+k+'}}',v)
assert '{{' not in s
open(out,'w').write(s);print('ok')
