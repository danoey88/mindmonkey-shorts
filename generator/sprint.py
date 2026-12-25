import sys,os,math,random,subprocess,wave
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np,cv2,cairocffi as C
import short1_banana as S
from short1_banana import W,H,FPS,ell,text,banana,cup,monkey,cl,sm,back,hx,surf,WH,INK,BR,BR2,FACE,OR,GR
Y=hx("FFE14D");RED=hx("E8432E");SR=44100
def bg(a,b):
    s,c=surf();c.set_source_rgb(*hx(a));c.paint();c.set_source_rgb(*hx(b))
    for i in range(0,24,2):
        q=i*math.pi/12;c.move_to(540,800);c.line_to(540+2400*math.cos(q),800+2400*math.sin(q));c.line_to(540+2400*math.cos(q+math.pi/12),800+2400*math.sin(q+math.pi/12));c.close_path();c.fill()
    return s
def rr(c,x,y,w,h,r):
    c.new_path();c.arc(x+w-r,y+r,r,-math.pi/2,0);c.arc(x+w-r,y+h-r,r,0,math.pi/2);c.arc(x+r,y+h-r,r,math.pi/2,math.pi);c.arc(x+r,y+r,r,math.pi,1.5*math.pi);c.close_path()
def panel(c,x,y,w,h,f=WH): rr(c,x,y,w,h,36);c.set_source_rgb(*f);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(10);c.stroke()
def title(c,a,b,k=1.,kb=None,f=Y):
    for s,y,col,kk in((a,205,WH,k),(b,340,f,k if kb is None else kb)):
        if s:
            c.select_font_face("Poppins",C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD);c.set_font_size(118);w=c.text_extents(s)[2]
            text(c,s,540,y,min(118,118*900/w),col,kk)
def mk(c,mood,look,x,y,k,t,dy=0):
    c.save();c.translate(x-540*k,y-770*k);c.scale(k,k)
    c.rectangle(290,1300,500,2000);c.set_source_rgb(*OR);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(10);c.stroke()
    monkey(c,mood,look,dy,t);c.rectangle(295,1290+dy,490,80-dy);c.set_source_rgb(*OR);c.fill();c.restore()
def bar(c,t,end,y=408):
    k=max(0,1-t/end);w=max(26,860*k);rr(c,110,y,860,28,14);c.set_source_rgba(0,0,0,.45);c.fill();rr(c,110,y,w,28,14);c.set_source_rgb(*(RED if k<.38 else Y));c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(5);c.stroke()
punch=lambda t:1+.05*max(0,1-t/.35)+.025*math.sin(t*9)
rc=random.Random(4);CF=[(rc.uniform(-1,1),rc.uniform(.5,1.2),rc.uniform(0,6),rc.choice([OR,GR,WH,RED,hx("3A8DFF")])) for _ in range(60)]
def confetti(c,a):
    if a<=0:return
    for vx,vy,p,col in CF:
        c.save();c.translate(540+vx*760*a**.7,1100-1250*vy*a+1150*a*a);c.rotate(p+a*7);c.rectangle(-15,-9,30,18);c.set_source_rgb(*col);c.fill();c.restore()
# ---------- sound: every type and day gets its own key, pattern and tempo
def tone(f,d,dec,h=.3): u=np.arange(int(d*SR))/SR;return(np.sin(2*np.pi*f*u)+h*np.sin(4*np.pi*f*u)+h*.5*np.sin(6*np.pi*f*u))*np.exp(-u/dec)*np.minimum(1,u/.004)
mid=lambda q:440*2**((q-69)/12)
def audio(path,dur,seed,ticks,win,ev=()):
    n=int(dur*SR);m=np.zeros(n+2*SR);g=np.random.default_rng(seed);r=random.Random(seed)
    def add(x,t,v): i=int(t*SR);m[i:i+len(x)]+=x[:max(0,len(m)-i)]*v
    key=r.choice([57,59,60,62,64]);sc=[0,2,4,7,9,12];pat=[r.choice(sc) for _ in range(8)];bt=60/r.choice([104,112,120,128]);roots=r.choice([[0,-3,-7,-5],[0,-5,-3,-7],[0,5,-3,-5]])
    t=0;i=0
    while t<win-.1:
        if i%2==0: add(tone(mid(key-24+roots[(i//8)%4]),.4,.16),t,.42)
        add(tone(mid(key+pat[i%8]),.3,.1),t,.17)
        k=g.standard_normal(int(.04*SR));add(np.diff(k,prepend=0)*np.exp(-np.arange(len(k))/SR*90),t+bt/4,.06);t+=bt/2;i+=1
    for q,x in enumerate(ticks): add(tone(880 if q<len(ticks)-1 else 1175,.2,.05),x,.42)
    for x,kind,d in ev:
        if kind=="swish": k=int(d*SR);z=np.convolve(g.standard_normal(k),np.ones(14)/14,"same");add(z*np.sin(np.pi*np.arange(k)/k)**2,x,.75)
        if kind=="no":
            for q,f in enumerate((311,294,277,233)): add(tone(f,.4,.14 if q<3 else .3,.6),x+q*.19,.3)
    for q,f in enumerate((12,16,19,24,19,24)): add(tone(mid(key+f),.5,.2),win+.05+q*.11,.32)
    m=m[:n];m[-2500:]*=np.linspace(1,0,2500);m=np.tanh(m*1.3);m*=.88/np.abs(m).max()
    with wave.open(path,"wb") as w: w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((m*32767).astype("<i2").tobytes())
# ---------- 1. spot the different monkey
def head(c,x,y,k,look=1,mouth=1,tuft=3,brow=2):
    c.save();c.translate(x,y);c.scale(k,k)
    for s in(-1,1): ell(c,s*245,10,80,86,BR,INK,14);ell(c,s*248,14,46,52,FACE)
    for s in(-1,0,1)[:tuft]:
        c.move_to(s*50-30,-205);c.curve_to(s*60-24,-290,s*80,-310,s*95,-325);c.curve_to(s*90+20,-280,s*50+36,-240,s*50+32,-200);c.close_path();c.set_source_rgb(*BR);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(12);c.stroke()
    ell(c,0,0,238,228,BR,INK,14)
    for s in(-1,1): ell(c,s*82,-32,104,110,FACE)
    ell(c,0,92,168,112,FACE)
    for s in(-1,1):
        ell(c,s*80,-30,56,62,WH,INK,10);ell(c,s*80+look*26,-26,28,28,INK)
        if s<0 or brow==2: c.move_to(s*40,-112);c.curve_to(s*70,-136,s*105,-132,s*124,-108);c.set_source_rgb(*BR2);c.set_line_width(24);c.set_line_cap(C.LINE_CAP_ROUND);c.stroke()
    ell(c,-17,62,9,7,BR2);ell(c,17,62,9,7,BR2)
    y0=118 if mouth>0 else 158;c.move_to(-72,y0);c.curve_to(-40,y0+62*mouth,40,y0+62*mouth,72,y0);c.set_source_rgb(*INK);c.set_line_width(18);c.set_line_cap(C.LINE_CAP_ROUND);c.stroke();c.restore()
SP=[(4,5,dict(look=-1),"HE LOOKS LEFT!","1FA7A0","27B8B0"),(5,6,dict(mouth=-1),"HE'S SAD!","E8743B","F28349"),(6,7,dict(tuft=2),"MISSING HAIR!","6C5CE7","7C6DF0"),(7,8,dict(brow=1),"ONE EYEBROW!","D6457A","E3578A")]
def spot(d):
    nx,ny,v,why,a,b=SP[d];r=random.Random(100+d);cw=960/nx;ch=min(1080/ny,cw*1.0);k=min(cw/690,ch/600);oy=440+(1080-ch*ny)/2
    odd=(r.randrange(1,nx-1),r.randrange(1,ny-1));pos=lambda i,j:(60+cw*(i+.5),oy+ch*(j+.5)+20*k)
    B=bg(a,b);G,c=surf();c.set_source_surface(B);c.paint()
    for i in range(nx):
        for j in range(ny): head(c,*pos(i,j),k,**(v if (i,j)==odd else {}))
    hunt=[8,8.5,8,8][d];D=hunt+2.3;x,y=pos(*odd);v2=d>1
    def f(c,t):
        if v2 and t<hunt:
            c.set_source_surface(B);c.paint()
            for i in range(nx):
                for j in range(ny):
                    X,Z=pos(i,j);a=(26*max(0,1-t/1.4)+7)*k/.23;head(c,X,Z-a*abs(math.sin(t*5-i*.55-j*.4)),k,**(v if (i,j)==odd else {}))
            bar(c,t,hunt)
        else: c.set_source_surface(G);c.paint()
        if v2 and t<hunt-3: title(c,"FIND THE ODD ONE",f"{int(hunt)} SECONDS. GO!",1,punch(t))
        elif t<hunt-3: title(c,"ONE MONKEY","IS DIFFERENT!")
        elif t<hunt: title(c,"FOUND HIM?",str(3-int(min(2.99,t-hunt+3))))
        else:
            q=t-hunt;c.set_source_rgba(0,0,0,.62*sm(q/.2));c.paint();z=1+1.5*back(q/.35);R=360*k*z
            X=min(max(x,R+20),W-R-20);ell(c,X,y,R,R,Y,INK,12);head(c,X,y+10*k*z,k*z,**v);title(c,"HERE HE IS!",why,back(q/.3));v2 and text(c,"HOW FAST WERE YOU?",540,1440 if y<1000 else 520,74,WH,back((q-.5)/.3) if q>.5 else .001)
    print("spot",d+1,"odd at col",odd[0]+1,"row",odd[1]+1);return D,f,[hunt-3,hunt-2,hunt-1],hunt,()
# ---------- 2. illusions
def illusion(d):
    B=bg(*[("3B2F63","44376F"),("16324F","1B3B5C"),("7A2E3B","873746"),("23513F","2A5E4A")][d]);v2=d>1;T=4.8 if v2 else 6.3;D=T+(4.2 if v2 else 4.9)
    X,Yy,PW,PH=90,480,900,620
    def f(c,t):
        c.set_source_surface(B);c.paint();p=sm((t-T)/1.6);done=t>T+1.3
        if d==0:
            panel(c,X,Yy,PW,PH);g=C.LinearGradient(X,0,X+PW,0);m=.5
            for o,v in((0,.08),(1,.92)): v=v+(.8-v)*p;g.add_color_stop_rgb(o,v,v,v)
            rr(c,X+5,Yy+5,PW-10,PH-10,32);c.set_source(g);c.fill();c.rectangle(X+90,Yy+245,PW-180,130);c.set_source_rgb(m,m,m);c.fill();q=("IS THIS BAR","ONE COLOUR?","YES!","ONE FLAT GREY")
        elif d==1:
            cx,cy,R=540,Yy+310,275;panel(c,X,Yy,PW,PH,hx("0C1B2C"));n=8
            for k in range(n):
                th=math.pi*k/n
                if p>0: c.move_to(cx-R*math.cos(th),cy-R*math.sin(th));c.line_to(cx+R*math.cos(th),cy+R*math.sin(th));c.set_source_rgba(1,.88,.3,.75*p);c.set_line_width(5);c.stroke()
            for k in range(n):
                th=math.pi*k/n;u=R*math.cos(t*2.1-th);ell(c,cx+u*math.cos(th),cy+u*math.sin(th),22,22,WH if k or p<.5 else hx("FF5A5A"))
            q=("IS THIS RING","ROLLING?","NOPE!","ONLY STRAIGHT LINES")
        elif d==2:
            panel(c,X,Yy,PW,PH);x0,x1=290,790
            if p>0:
                c.set_dash([18,14]);c.set_line_width(6);c.set_source_rgba(*RED,p)
                for x in(x0,x1): c.move_to(x,Yy+60);c.line_to(x,Yy+560);c.stroke()
                c.set_dash([])
            for y,s,l in((Yy+190,-1,"A"),(Yy+430,1,"B")):
                c.set_source_rgb(*INK);c.set_line_width(16);c.set_line_cap(C.LINE_CAP_ROUND);c.move_to(x0,y);c.line_to(x1,y);c.stroke();c.set_source_rgba(*INK,1-p)
                for x,e in((x0,1),(x1,-1)):
                    for v in(-1,1): c.move_to(x,y);c.line_to(x-s*e*85,y+v*72);c.stroke()
                text(c,l,165,y,80,Y,1,0,20)
            q=("WHICH LINE","IS LONGER?","NEITHER!","SAME LENGTH")
        else:
            c.save();rr(c,X,Yy,PW,PH,36);c.clip();c.set_source_rgb(.55,.55,.55);c.paint();rh=PH/9;tw=100;of=[(z+(.05*math.sin(t*4+j) if v2 else 0)) for j,z in enumerate([0,.25,.5,.25,0,.25,.5,.25,0])]
            for r in range(9):
                o=of[r]*tw*(1-p)
                for k in range(-2,11):
                    c.rectangle(X+k*tw+o,Yy+r*rh+3,tw,rh-6);v=.04 if k%2 else .97;c.set_source_rgb(v,v,v);c.fill()
            c.restore();rr(c,X,Yy,PW,PH,36);c.set_source_rgb(*INK);c.set_line_width(10);c.stroke();q=("ARE THESE ROWS","STRAIGHT?","YES!","PERFECTLY STRAIGHT")
        mk(c,"shock" if done else "watch",math.sin(t*4) if v2 and t<T else 0,540,1405 if v2 else 1335,.62,t,-22*abs(math.sin(t*5)) if v2 and t<T else 0)
        if v2 and t<T: bar(c,t,T,418);title(c,*(("A OR B? QUICK!","WHICH IS LONGER?") if d==2 else ("QUICK! ARE THE ROWS","STRAIGHT OR SLANTED?")),1,punch(t))
        elif t<T: title(c,q[0],q[1])
        elif done: title(c,q[2],q[3],back((t-T-1.3)/.3));v2 and text(c,"DID IT FOOL YOU?",540,1162,72,Y,back((t-T-1.9)/.3) if t>T+1.9 else .001)
        else: title(c,"WATCH...","")
    return D,f,[],T+1.3,((T,"swish",1.4),)
# ---------- 3. ropes
def bomb(c,x,y):
    ell(c,x,y+8,48,48,hx("33333D"),INK,8);c.move_to(x+26,y-34);c.curve_to(x+36,y-62,x+58,y-52,x+62,y-70);c.set_source_rgb(*INK);c.set_line_width(9);c.stroke();ell(c,x+63,y-74,12,12,hx("FF9A2E"));ell(c,x-16,y-8,11,11,WH)
def rope(d):
    n=[3,4,5,5][d];K=[7,9,9,10][d];r=random.Random(300+d*7);B=bg(*[("3A9BDC","49A8E6"),("4CAF6D","5ABB7A"),("F0A030","F6AE45"),("9B59B6","A869C2")][d])
    while True:                                  # only neighbours swap, so every crossing is a clean X
        o=list(range(n));st=[o[:]];prev=set()
        for _ in range(K):
            pr=[i for i in range(n-1)];r.shuffle(pr);us=set();sw=[];lim=1 if n<4 else r.choice([1,2,2])
            for i in pr:
                if i in us or i+1 in us or i in prev or len(sw)>=lim: continue
                sw.append(i);us|={i,i+1}
            if not sw: sw=[pr[0]]
            for i in sw:o[i],o[i+1]=o[i+1],o[i]
            prev=set(sw);st.append(o[:])
        goal=r.randrange(n);path=[s.index(goal) for s in st]
        if path[-1]!=path[0] and sum(a!=b for a,b in zip(path,path[1:]))>=K*.45 and len(set(path))>=min(n,3): break
    y0,y1=520,1230;sx=[540+(i-(n-1)/2)*(860/n) for i in range(n)];col=hx("F4E3C1")
    def pt(q,u): v=u*K;i=min(K-1,int(v));a,b=sx[st[i].index(q)],sx[st[i+1].index(q)];return a+(b-a)*sm((v-i)),y0+(y1-y0)*u
    def seg(c,q,u0,u1,colr,wd):
        N=max(2,int((u1-u0)*K*14))
        for w_,cc in((wd+12,INK),(wd,colr)):
            c.set_line_cap(C.LINE_CAP_BUTT);c.new_path()
            for i in range(N+1): c.line_to(*pt(q,u0+(u1-u0)*i/N))
            c.set_source_rgb(*cc);c.set_line_width(w_);c.stroke()
    G,c=surf();c.set_source_surface(B);c.paint()
    for i in range(K):
        qs=list(range(n));r.shuffle(qs)
        for q in qs: seg(c,q,max(0,i/K-.004),min(1,(i+1)/K+.004),col,18)
    end=st[-1].index(goal)
    for i in range(n):
        if d<2:text(c,"ABCDE"[i],sx[i],470,92,WH,1,0,24)
        if d>1:continue
        if i==end:c.save();c.translate(sx[i],1300);c.scale(.8,.8);banana(c,0,0);c.restore()
        else:bomb(c,sx[i],1300)
    v2=d>1;hunt=[8.5,9.5,8.5,9][d];D=hunt+(3 if v2 else 3.3);print("rope",d+1,"answer","ABCDE"[goal],"ends at slot",end+1)
    def f(c,t):
        c.set_source_surface(G);c.paint();u=sm((t-hunt)/1.5)
        if v2:
            for i in range(n):
                live=t<hunt;j=abs(math.sin(t*5-i*.7)) if live else 0;text(c,"ABCDE"[i],sx[i],482,92,WH,1+.16*j,0,24)
                if i==end:c.save();c.translate(sx[i],1300-16*j);c.scale(.8+.1*j,.8+.1*j);banana(c,0,0);c.restore()
                else:
                    X=sx[i]+(5*math.sin(t*38+i) if live else 0);bomb(c,X,1300)
                    if live:
                        z=12+9*abs(math.sin(t*17+i*2));ell(c,X+63,1226,z,z,hx("FFE14D"));ell(c,X+63,1226,z*.5,z*.5,WH)
            if t<hunt:bar(c,t,hunt,404)
        if v2 and t<hunt-3: title(c,"4 BOMBS, 1 BANANA","PICK A ROPE. GO!",1,punch(t))
        elif t<hunt-3: title(c,"WHICH ROPE GETS","THE BANANA?")
        elif t<hunt: title(c,"LOCK IT IN!",str(3-int(min(2.99,t-hunt+3))))
        else:
            seg(c,goal,0,max(.01,u),RED,22);text(c,"ABCDE"[goal],sx[goal],482 if v2 else 470,92,Y,1+.35*back((t-hunt)/.3),0,24)
            if u>.98: title(c,"IT'S "+"ABCDE"[goal]+"!","WHAT DID YOU PICK?" if v2 else "DID YOU GET IT?",back((t-hunt-1.5)/.3))
        won=t>hunt+1.5;mk(c,"happy" if won else "watch",0,540,1570,.6,t,-60*abs(math.sin((t-hunt)*8)) if won else 0);confetti(c,t-hunt-1.5)
    return D,f,[hunt-3,hunt-2,hunt-1],hunt+1.5,((hunt,"swish",1.4),)
# ---------- 4. memory
def item(c,n,x,y,k):
    if k<=.01:return
    c.save();c.translate(x,y);c.scale(k,k);c.set_line_join(C.LINE_JOIN_ROUND)
    def done(col): c.close_path();c.set_source_rgb(*col);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(9);c.stroke()
    if n=="BANANA":banana(c,-3,6)
    elif n=="CUP":c.scale(.62,.62);cup(c,0,110)
    elif n=="STAR":
        for i in range(10): q=-math.pi/2+i*math.pi/5;R=80 if i%2==0 else 36;c.line_to(R*math.cos(q),R*math.sin(q))
        done(hx("FFC21A"))
    elif n=="HEART":c.move_to(0,72);c.curve_to(-120,-10,-70,-95,0,-35);c.curve_to(70,-95,120,-10,0,72);done(RED)
    elif n=="MOON":c.arc(0,0,76,.6,5.2);c.curve_to(-20,-40,-10,50,62,42);done(hx("9FC5FF"))
    elif n=="DIAMOND":
        for p in((-45,-60),(45,-60),(82,-14),(0,76),(-82,-14)):c.line_to(*p)
        done(hx("4FD8E8"))
    elif n=="BOLT":
        for p in((14,-84),(-52,12),(-8,12),(-22,84),(54,-20),(8,-20)):c.line_to(*p)
        done(hx("FF9A2E"))
    elif n=="FISH":
        for p in((40,0),(90,-46),(90,46)):c.line_to(*p)
        done(hx("2F7FE0"));ell(c,-8,0,72,46,hx("3A8DFF"),INK,9);ell(c,-44,-8,8,8,INK)
    elif n=="APPLE":ell(c,-24,14,48,56,hx("7BC043"),INK,9);ell(c,24,14,48,56,hx("7BC043"),INK,9);ell(c,0,18,48,50,hx("7BC043"));c.move_to(0,-28);c.curve_to(0,-55,10,-70,24,-80);c.set_source_rgb(*BR2);c.set_line_width(12);c.stroke()
    elif n=="BALL":
        ell(c,0,0,74,74,WH,INK,9)
        for i in(0,2,4):c.move_to(0,0);c.arc(0,0,69,i*math.pi/3,(i+1)*math.pi/3);c.close_path();c.set_source_rgb(*[RED,hx("3A8DFF"),hx("FFC21A")][i//2]);c.fill()
    elif n=="BOMB":c.scale(1.3,1.3);bomb(c,0,6)
    elif n=="CLOUD":
        for a in(1,0):
            for x_,y_,q in((-44,16,36),(0,-10,50),(46,14,38),(0,26,40)):ell(c,x_,y_,q+9*a,q+9*a,INK if a else hx("C9D6E8"))
    c.restore()
IT=["BANANA","CUP","STAR","HEART","MOON","DIAMOND","BOLT","FISH","APPLE","BALL","BOMB","CLOUD"]
def memory(d):
    n=[6,8,9,12][d];r=random.Random([500,511,502,503][d]);its=r.sample(IT,n);gone=its[r.randrange(n)];rest=[i for i in its if i!=gone];r.shuffle(rest)
    B=bg(*[("D9488B","E55A9A"),("2D7DD2","3C8BDD"),("2FA36B","3DB07A"),("5B3FA0","694EAE")][d]);SH=[4,4.2,4.2,5][d];Q=SH+.6;hunt=Q+5;D=hunt+2.6;print("memory",d+1,"missing",gone)
    def lay(m):
        rows=math.ceil(m/3);g=min(250,740/rows);return[(540+((i%3)-(min(3,m-i//3*3)-1)/2)*280,835+(i//3-(rows-1)/2)*g) for i in range(m)],min(1.15,g/200)
    P,k1=lay(n);R,k2=lay(n-1)
    def f(c,t):
        c.set_source_surface(B);c.paint();panel(c,80,450,920,840)
        if t<SH:
            for i,p in zip(its,P):item(c,i,*p,k1)
            title(c,"REMEMBER","ALL OF THESE!");rr(c,140,1238,800,26,13);c.set_source_rgb(.85,.85,.88);c.fill();w=max(26,800*(1-t/SH));rr(c,140,1238,w,26,13);c.set_source_rgb(*RED);c.fill()
        elif t<Q: text(c,"?",540,870,420,Y,back((t-SH)/.3));title(c,"ONE IS","LEAVING...")
        else:
            a=t>=hunt
            for i,p in zip(rest,R):item(c,i,*p,k2*back((t-Q)/.25))
            if a:
                q=t-hunt;rr(c,80,450,920,840,36);c.set_source_rgba(1,1,1,.8*sm(q/.2));c.fill();item(c,gone,540,850,2.6*back(q/.35));title(c,"IT WAS THE",gone+"!",back(q/.3));confetti(c,q)
            elif t<hunt-3:title(c,"WHAT'S","MISSING?")
            else:title(c,"WHAT'S MISSING?",str(3-int(min(2.99,t-hunt+3))))
        mk(c,"happy" if t>=hunt else "watch",0,540,1530,.58,t)
    return D,f,[hunt-3,hunt-2,hunt-1],hunt,((SH,"swish",.5),)
# ---------- 5. cups (day 1 is short1_banana)
def cups(d):
    n=[3,3,4,4][d];m=[0,20,18,22][d];v0=[0,.5,.5,.46][d];r=random.Random(700+d);sx=[540+(i-(n-1)/2)*([290,250][n-3]) for i in range(n)];ks=[1,.92][n-3]
    while True:
        s=list(range(n));pl=[];mv=0;last=None;b0=r.randrange(n)
        for i in range(m):
            p=r.choice([(a,b) for a in range(n) for b in range(a+1,n) if (a,b)!=last]);last=p;a,b=s.index(p[0]),s.index(p[1]);pl.append((a,b,max([0,.23,.25,.22][d],v0-.02*i)));s[a],s[b]=s[b],s[a];mv+=b0 in(a,b)
        if s[b0]!=b0 and mv>=m*.5:break
    wr=next(i for i in range(n) if i!=b0 and s[i]!=b0);t=1.2;SW=[]
    for a,b,q in pl:SW.append((t,q,a,b));t+=q+.045
    TS=t;T3=TS+.2;TW=T3+2.4;TR=TW+1.3;D=TR+2;B=bg(*[0,("E94F64","F0606F"),("2AA6B8","38B3C4"),("6A4BC4","785ACF")][d]);ty=S.TY;print("cups",d+1,"start","ABCD"[b0],"answer","ABCD"[s[b0]],"monkey picks","ABCD"[s[wr]])
    def P(t):
        q=list(range(n))
        for st,du,a,b in SW:
            if t<st:break
            if t<st+du:
                u=sm((t-st)/du);o=[(sx[q[k]],0.) for k in range(n)];o[a]=(sx[q[a]]+(sx[q[b]]-sx[q[a]])*u,math.sin(math.pi*u));o[b]=(sx[q[b]]+(sx[q[a]]-sx[q[b]])*u,-math.sin(math.pi*u));return o
            q[a],q[b]=q[b],q[a]
        return[(sx[q[k]],0.) for k in range(n)]
    def f(c,t):
        c.set_source_surface(B);c.paint();p=P(t);won=t>=TR
        monkey(c,"happy" if won else "shock" if t>TW+.3 else "watch",0 if won or t<.8 else (p[wr][0]-540)/330,-46*abs(math.sin((t-TR)*8)) if won else 0,t);S.table(c)
        for k in sorted(range(n),key=lambda k:p[k][1]):
            x,z=p[k];y=ty+60+z*62;kk=ks*(1+.13*z);up=(1-sm((t-.5)/.35) if t<1.2 else back((t-TR)/.3) if won else 0) if k==b0 else sm((t-TW)/.25)*(1-sm((t-TR)/.25)) if k==wr else 0
            c.save();c.translate(x,y+4);c.scale(135*kk,24);c.arc(0,0,1,0,7);c.restore();c.set_source_rgba(0,0,0,.25);c.fill()
            if k==b0 and up>.02:banana(c,x,y-38)
            cup(c,x,y-168*up,kk,0)
        if t<3.4:title(c,["","ROUND 2:","NOW 4 CUPS!","FINAL BOSS:"][d],"FIND THE BANANA")
        elif t<TS:title(c,"KEEP WATCHING...","") if t>5 else None
        elif t<TW:title(c,"WHICH ONE?","",back((t-TS)/.3));text(c,str(3-int(min(2.99,max(0,t-T3)/.8))),935,560,190,Y)
        elif TW+.3<t<TR:text(c,"NOPE!",540,290,170,hx("FF8A70") if d!=1 else Y,back((t-TW-.3)/.25),-.06)
        elif won:title(c,"IT WAS "+"ABCD"[s[b0]]+"!","DID YOU GET IT?",back((t-TR)/.3))
        if TS<=t:
            for q in range(n):text(c,"ABCD"[q],sx[q],ty+175,96,Y if won and q==s[b0] else WH,1)
        confetti(c,t-TR)
    return D,f,[T3,T3+.8,T3+1.6],TR,tuple((a,"swish",b) for a,b,_,_ in SW)+((TW+.3,"no",0),)
KIND={"spot":spot,"illusion":illusion,"rope":rope,"memory":memory,"cups":cups}
def frame(f,t): s,c=surf();f(c,t);s.flush();return cv2.cvtColor(np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4),cv2.COLOR_BGRA2RGB)
def make(kind,d,out):
    D,f,tk,win,ev=KIND[kind](d);w=out[:-4]+".wav";audio(w,D,hash_(kind,d),tk,win,ev);N=int(D*FPS)
    p=subprocess.Popen(f"ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {FPS} -i - -i {w} -af loudnorm=I=-14:TP=-1.5 -ar 44100 -c:v libx264 -preset veryfast -crf 19 -pix_fmt yuv420p -c:a aac -b:a 160k -shortest -movflags +faststart {out}.tmp.mp4".split(),stdin=subprocess.PIPE)
    for i in range(N):p.stdin.write(frame(f,i/FPS).tobytes())
    p.stdin.close();assert p.wait()==0;os.rename(out+".tmp.mp4",out);os.remove(w)
def hash_(k,d): return sum(map(ord,k))*10+d
if __name__=="__main__":
    if sys.argv[1]=="sheet":
        for kind in sys.argv[3:]:
            rows=[]
            for d in range(1 if kind=="cups" else 0,4):
                D,f,tk,win,ev=KIND[kind](d);rows.append(np.hstack([cv2.resize(frame(f,t),(270,480),interpolation=cv2.INTER_AREA) for t in (0.1,win-1.6 if kind!="illusion" else 3,win+.9)]))
            cv2.imwrite(f"{sys.argv[2]}/{kind}.png",cv2.cvtColor(np.vstack([np.hstack(rows[:2]),np.hstack(rows[2:]) if len(rows)==4 else np.hstack([rows[2],rows[2]*0])]),cv2.COLOR_RGB2BGR))
    else: make(sys.argv[1],int(sys.argv[2]),sys.argv[3])
