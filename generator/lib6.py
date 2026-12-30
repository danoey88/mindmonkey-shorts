"shared pieces for weeks 6-8"
import week5 as W5
from week5 import *
SK=hx("8FC1E8");GY=hx("8A8A95");DK=hx("1C1C28");SKN=hx("E8A66F");OG=hx("FF8A1F")
def O(L,ans=None,y0=500,h=200,z=92,gap=24):
    def d(c,t,u,l):
        for i,s in enumerate(L):
            y=y0+i*(h+gap);k=pop(u,i*.12) if ans is None else 1;on=ans==i;c.save();c.translate(540,y+h/2);kk=max(.01,k)*(1+(.03*math.sin(t*9) if on else 0));c.scale(kk,kk);panel(c,-450,-h/2,900,h,GN if on else CR if ans is None else GY);tx(c,s,0,0,min(z,840/max(1,len(s))*1.55),WH);c.restore()
    return d
def TT(*R,gap=0.):
    return lambda c,t,u,l:[tx(c,s,540,y,z,col,pop(u,i*gap) if gap else 1) for i,(s,y,z,col) in enumerate(R)]
def AND(*F): return lambda c,t,u,l:[f(c,t,u,l) for f in F]
def poly(c,P,f,w=10,al=1):
    c.new_path();[c.line_to(*p) for p in P];c.close_path();c.set_source_rgba(*f,al);c.fill_preserve() if w else c.fill()
    if w: c.set_source_rgb(*INK);c.set_line_width(w);c.set_line_join(C.LINE_JOIN_ROUND);c.stroke()
def ring(c,x,y,r,col,w=12): c.new_path();c.arc(x,y,r,0,7);c.set_source_rgb(*col);c.set_line_width(w);c.stroke()
def arr(c,x,y,a,k=1,col=WH):
    c.save();c.translate(x,y);c.rotate(a);c.scale(k,k);poly(c,[(-50,-16),(8,-16),(8,-46),(60,0),(8,46),(8,16),(-50,16)],col,9);c.restore()
def cat(c,x,y,k,col=OG,stripes=1):
    c.save();c.translate(x,y);c.scale(k,k)
    for s in(-1,1): poly(c,[(s*150,-60),(s*130,-200),(s*40,-130)],col,12)
    ell(c,0,0,170,150,col,INK,13)
    if stripes: [ln(c,q*50,-140,q*36,-85,INK,16) for q in(-1,0,1)]
    for s in(-1,1): ell(c,s*62,-15,24,30,WH,INK,7);ell(c,s*62,-12,11,15,INK);[ln(c,s*90,40+q*18,s*190,30+q*30,INK,7) for q in(0,1)]
    ell(c,0,38,18,12,PK,INK,5);c.restore()
def earth(c,x,y,r): ell(c,x,y,r,r,BL,INK,12);c.save();c.new_path();c.arc(x,y,r-5,0,7);c.clip();[ell(c,x+a*r,y+b*r,p*r,q*r,GN) for a,b,p,q in((-.4,-.3,.4,.3),(.45,.1,.32,.45),(-.2,.6,.3,.22))];c.restore()
def sun(c,x,y,r,t=0): [ln(c,x+(r+22)*math.cos(i*.524+t*.4),y+(r+22)*math.sin(i*.524+t*.4),x+(r+62)*math.cos(i*.524+t*.4),y+(r+62)*math.sin(i*.524+t*.4),hx("FFB52E"),18) for i in range(12)];ell(c,x,y,r,r,hx("FFD23A"),INK,12)
def drop(c,x,y,k,f=BL): c.save();c.translate(x,y);c.scale(k,k);c.move_to(0,-70);c.curve_to(20,-30,50,0,50,28);c.arc(0,28,50,0,math.pi);c.curve_to(-50,0,-20,-30,0,-70);c.set_source_rgb(*f);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(8);c.stroke();c.restore()
def glass(c,x,y,w,h,lv,f=hx("6EC1F0")):
    c.rectangle(x-w/2,y-h*lv,w,h*lv);c.set_source_rgb(*f);c.fill();c.move_to(x-w/2,y-h);c.line_to(x-w/2,y);c.line_to(x+w/2,y);c.line_to(x+w/2,y-h);c.set_source_rgb(*WH);c.set_line_width(16);c.set_line_join(C.LINE_JOIN_ROUND);c.stroke()
def main(mod,pre):
    A=mod["ALL"]
    if sys.argv[1]=="sheet":
        R=[]
        for n in (sys.argv[3:] or A):
            try:
                D,f,v,tk,win,ev=A[n]();e=v.env(D);R.append(np.hstack([cv2.resize(fr(f,t,e[int(t*30)]),(216,384),interpolation=cv2.INTER_AREA) for t in(.3,D*.3,win-.8,win+1.6,D-.4)]));print(n,"len",round(D,1),"win",round(win,1))
            except Exception as x: import traceback;print("FAIL",n,traceback.format_exc()[-400:])
        if len(R)%2: R.append(R[0]*0)
        cv2.imwrite(sys.argv[2],cv2.cvtColor(np.vstack([np.hstack(R[i:i+2]) for i in range(0,len(R),2)]),cv2.COLOR_RGB2BGR))
    elif sys.argv[1]=="list": print(*A,sep="\n")
    else: make(sys.argv[1],sys.argv[2])
def reg(names,pre): K.ALL.clear();K.ALL.update({f"{pre}_{i+1:02d}_{g.__name__}":g for i,g in enumerate(names)});assert len(K.ALL)==len(names)
