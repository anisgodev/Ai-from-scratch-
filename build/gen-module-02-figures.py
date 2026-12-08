import math,sys
src,out=sys.argv[1],sys.argv[2]
s=open(src).read()
f=lambda v:f"{v:.1f}"
# bowl
bx=lambda w:60+w*70; by=lambda L:250-L*22
pts=[(bx(w/20),by((w/20-3)**2+1)) for w in range(0,121)]
R={}
R['BOWL']="M"+" L".join(f"{f(x)},{f(y)}" for x,y in pts)
R['BOWLXT']="".join(f'<text x="{f(bx(w))}" y="266">{w}</text>' for w in range(7))
R['BOWLYT']="".join(f'<text x="54" y="{f(by(L)+4)}">{L}</text>' for L in range(0,11,2))
R['TANGENT']=f'x1="{f(bx(4.2))}" y1="{f(by(1.8))}" x2="{f(bx(5.8))}" y2="{f(by(8.2))}"'
R['TANLABEL']='x="330" y="58"'
steps=[5,4,3.5,3.25]
st=[]
for i,w in enumerate(steps):
    L=(w-3)**2+1; st.append(f'<circle cx="{f(bx(w))}" cy="{f(by(L))}" r="6" fill="#ea580c"/>')
    if i+1<len(steps):
        w2=steps[i+1];L2=(w2-3)**2+1
        x1,y1,x2,y2=bx(w),by(L)-12,bx(w2)+4,by(L2)-12
        st.append(f'<path d="M{f(x1)},{f(y1)} Q{f((x1+x2)/2)},{f(min(y1,y2)-22)} {f(x2)},{f(y2)}" fill="none" stroke="#ea580c" stroke-width="2" marker-end="url(#s5)"/>')
R['STEPS']="\n    ".join(st)
R['MIN']=f'cx="{f(bx(3))}" cy="{f(by(1))}"'
R['MINLABEL']='x="190" y="240"'
# cover bowl
cx=lambda w:40+w*58; cy=lambda L:230-L*21
R['COVERBOWL']="M"+" L".join(f"{f(cx(w/20))},{f(cy((w/20-3)**2+1))}" for w in range(0,121))
R['COVERSTEPS']="".join(f'<circle cx="{f(cx(w))}" cy="{f(cy((w-3)**2+1))}" r="{r}"/>' for w,r in [(5.6,9),(4.6,8),(3.8,7),(3.3,6)])
# grid
g=[];cell,gap,ox,oy=22,3,20,30
free_not={35,58,71,93}
for i in range(100):
    r,c=divmod(i,10);x=ox+c*(cell+gap);y=oy+r*(cell+gap)
    spam=i<20; fr=(i<12) or (i in free_not)
    fill="#ea580c" if spam else "#c9d3e3"
    stroke=' stroke="#1b2333" stroke-width="2.5"' if fr else ''
    g.append(f'<rect x="{x}" y="{y}" width="{cell}" height="{cell}" rx="3" fill="{fill}"{stroke}/>')
R['GRID']="\n    ".join(g)
# sigmoid
sx=lambda z:60+(z+6)*35; sig=lambda z:1/(1+math.exp(-z)); sy=lambda p:220-p*180
R['SIG']="M"+" L".join(f"{f(sx(z/10))},{f(sy(sig(z/10)))}" for z in range(-60,61))
R['SIGXT']="".join(f'<text x="{f(sx(z))}" y="236">{z}</text>' for z in range(-6,7,2))
cols={-3:"#c62828",-0.6:"#c62828",0:"#5b6577",3.3:"#d97706",3.5:"#d97706"}
R['SIGPTS']="".join(f'<circle cx="{f(sx(z))}" cy="{f(sy(sig(z)))}" r="5.5" fill="{c}" stroke="#fff" stroke-width="1.5"/>' for z,c in cols.items())
# bell
gx=lambda g:40+(g-110)*5.6; gy=lambda g:210-170*math.exp(-(g-160)**2/(2*14**2))
bp=[(gx(v/2),gy(v/2)) for v in range(220,421)]
R['BELL']="M"+" L".join(f"{f(x)},{f(y)}" for x,y in bp)
fp=[(gx(v/2),gy(v/2)) for v in range(292,349)]
R['BELLFILL']=f"M{f(gx(146))},210 L"+" L".join(f"{f(x)},{f(y)}" for x,y in fp)+f" L{f(gx(174))},210 Z"
R['BELLXT']="".join(f'<text x="{f(gx(v))}" y="226">{v}</text>' for v in range(110,211,10))
R['SD1']=f'x1="{f(gx(146))}" y1="210" x2="{f(gx(146))}" y2="{f(gy(146)-14)}"'
R['SD2']=f'x1="{f(gx(174))}" y1="210" x2="{f(gx(174))}" y2="{f(gy(174)-14)}"'
R['SDL1']=f'x="{f(gx(146)-4)}" y="{f(gy(146)-18)}"'
R['SDL2']=f'x="{f(gx(174)+4)}" y="{f(gy(174)-18)}"'
for k,v in R.items():
    assert '{{'+k+'}}' in s,k; s=s.replace('{{'+k+'}}',v)
assert '{{' not in s
open(out,'w').write(s)
print('ok')
