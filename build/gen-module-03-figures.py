import math,sys,random
src,out=sys.argv[1],sys.argv[2]
s=open(src).read()
f=lambda v:f"{v:.1f}"
RED,GREEN,ORANGE="#c62828","#65a30d","#f59e0b"
def fruit(x,y,k,r=7):
    if k=='o': return f'<rect x="{f(x-r)}" y="{f(y-r)}" width="{2*r}" height="{2*r}" rx="2" fill="{ORANGE}" stroke="#9a5b00" stroke-width="1.2"/>'
    return f'<circle cx="{f(x)}" cy="{f(y)}" r="{r}" fill="{RED if k=="r" else GREEN}"/>'
rnd=random.Random(7)
pop=[];samp=[]
for i in range(10):
    for j in range(7):
        x=40+i*28;y=52+j*24
        if i<3: k=rnd.choice('rroo')
        else: k=rnd.choice('rgo')
        pop.append(fruit(x,y,k));
        if i<3: samp.append(k)
samp[9]='g'  # one green apple slipped in
# make the population consistent for that one
idx=[n for n in range(70) if n//7<3][9]
i,j=divmod(idx,7); pop[idx]=fruit(40+i*28,52+j*24,'g')
R={'POP':"\n    ".join(pop)}
R['SAMPLE']="\n    ".join(fruit(425+(n%7)*30,58+(n//7)*32,k,9) for n,k in enumerate(samp))
# fit panels
xs=[0.05,0.18,0.3,0.42,0.55,0.68,0.8,0.93]; noise=[0.15,-0.2,0.1,-0.15,0.2,-0.1,0.15,-0.12]
ys=[math.sin(2*math.pi*x)+e for x,e in zip(xs,noise)]
n=len(xs);mx=sum(xs)/n;my=sum(ys)/n
b=sum((x-mx)*(y-my) for x,y in zip(xs,ys))/sum((x-mx)**2 for x in xs);a=my-b*mx
def panel(ox,title,col,path,verdict):
    px=lambda x:ox+20+x*170; py=lambda y:125-y*55
    out=[f'<text x="{ox+105}" y="18" text-anchor="middle" font-size="12.5" font-weight="800" fill="{col}">{title}</text>',
         f'<rect x="{ox+10}" y="30" width="190" height="180" rx="8" fill="#f6f8fb" stroke="#d7dce5"/>',
         f'<path d="{path(px,py)}" fill="none" stroke="{col}" stroke-width="3" stroke-linejoin="round"/>']
    out+= [f'<circle cx="{f(px(x))}" cy="{f(py(y))}" r="5" fill="#1e3a8a" stroke="#fff" stroke-width="1.5"/>' for x,y in zip(xs,ys)]
    out.append(f'<text x="{ox+105}" y="226" text-anchor="middle" font-size="10.5" fill="#1b2333">{verdict}</text>')
    return "\n    ".join(out)
line=lambda px,py:f"M{f(px(0))},{f(py(a))} L{f(px(1))},{f(py(a+b))}"
good=lambda px,py:"M"+" L".join(f"{f(px(t/100))},{f(py(math.sin(2*math.pi*t/100)))}" for t in range(101))
def over(px,py):
    P=[(px(0),py(ys[0]+0.5))]+[(px(x),py(y)) for x,y in zip(xs,ys)]+[(px(1),py(ys[-1]-0.6))]
    d=f"M{f(P[0][0])},{f(P[0][1])}"
    for i in range(len(P)-1):
        p0=P[max(i-1,0)];p1=P[i];p2=P[i+1];p3=P[min(i+2,len(P)-1)]
        c1=(p1[0]+(p2[0]-p0[0])/6*1.6,p1[1]+(p2[1]-p0[1])/6*1.6);c2=(p2[0]-(p3[0]-p1[0])/6*1.6,p2[1]-(p3[1]-p1[1])/6*1.6)
        d+=f" C{f(c1[0])},{f(c1[1])} {f(c2[0])},{f(c2[1])} {f(p2[0])},{f(p2[1])}"
    return d
R['FIT']="\n    ".join([panel(0,"Underfitting: too simple","#c62828",line,"Misses the wave. Bad on all data."),
                         panel(225,"Good fit","#0f766e",good,"Follows the pattern, ignores noise."),
                         panel(450,"Overfitting: memorised","#ea580c",over,"Hits every point. Bad on new data.")])
for k,v in R.items():
    assert '{{'+k+'}}' in s,k; s=s.replace('{{'+k+'}}',v)
assert '{{' not in s
open(out,'w').write(s);print('ok')
