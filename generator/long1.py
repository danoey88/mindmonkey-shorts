import sys,os,math,random,subprocess,wave
import numpy as np,cv2,cairocffi as C
import sprint as P, week2 as K
from sprint import hx,ell,text,banana,cup,cl,sm,back,rr,panel,item,bomb,IT,WH,INK,BR,BR2,FACE,OR,GR,Y,RED,confetti
from week2 import mon,hd
from voice import Track,SR
W,H,FPS=1920,1080,30;CX=1190
def surf(): s=C.ImageSurface(C.FORMAT_ARGB32,W,H);return s,C.Context(s)
def bg(a,b):
    s,c=surf();c.set_source_rgb(*hx(a));c.paint();c.set_source_rgb(*hx(b))
    for i in range(0,28,2):
        q=i*math.pi/14;c.move_to(CX,600);c.line_to(CX+2600*math.cos(q),600+2600*math.sin(q));c.line_to(CX+2600*math.cos(q+math.pi/14),600+2600*math.sin(q+math.pi/14));c.close_path();c.fill()
    return s
def fit(c,s,x,y,size,f,k=1,mx=1290):
    c.select_font_face("Poppins",C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD);c.set_font_size(size);w=c.text_extents(s)[2];text(c,s,x,y,min(size,size*mx/max(w,1)),f,k,0,22)
def ttl(c,a,b="",k=1,f=Y): fit(c,a,CX,75,86,WH,k);fit(c,b,CX,178,86,f,k) if b else None
def bar(c,t,end,y=1032):
    k=max(0,1-t/end);w=max(26,1240*k);rr(c,CX-620,y,1240,28,14);c.set_source_rgba(0,0,0,.45);c.fill();rr(c,CX-620,y,w,28,14);c.set_source_rgb(*(RED if k<.3 else Y));c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(5);c.stroke()
def vault(c,x,y,R,n,rot=0,t=0):
    ell(c,x,y,R,R,hx("8C98A8"),INK,12);ell(c,x,y,R*.86,R*.86,hx("B7C2CF"),INK,8)
    for i in range(10):
        a=-math.pi/2+i*math.pi/5;u,v=x+R*.68*math.cos(a),y+R*.68*math.sin(a);op=i<n;ell(c,u,v,R*.13,R*.13,hx("35C759") if op else RED,INK,6);text(c,str(i+1),u,v,R*.14,WH,1,0,8)
    c.save();c.translate(x,y);c.rotate(rot);c.scale(R/300,R/300)
    for i in range(3): c.save();c.rotate(i*math.pi/3);rr(c,-120,-16,240,32,16);c.set_source_rgb(*hx("5C6878"));c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(7);c.stroke();c.restore()
    ell(c,0,0,52,52,Y,INK,9);c.restore()
    c.save();c.translate(x,y);c.scale(R/520,R/520);banana(c,0,4);c.restore()
def conf(c,t,x=CX): c.save();c.translate(x-540,-330);confetti(c,t);c.restore()
class Lv:
    "one level: card, puzzle, countdown, reveal"
    def __init__(s,n,name,cols): s.n=n;s.v=Track();s.B=bg(*cols);s.name=name;s.v.say(f"Level {['one','two','three','four','five','six','seven','eight','nine','ten'][n-1]}.",.25);s.t0=max(1.7,s.v.now);s.v.now=s.t0;s.ev=[];s.tk=[]
    def hunt(s,sec): s.h=s.v.now+sec;s.a=s.v.now;s.tk=[s.h-3,s.h-2,s.h-1];s.v.now=s.h+.2
    def done(s,draw):
        D=s.v.end()+.7
        def f(c,t,e):
            c.set_source_surface(s.B);c.paint()
            if t<s.t0:
                k=back(t/.35);vault(c,CX,560,330*max(.02,k),s.n-1,t*1.5);text(c,f"LEVEL {s.n}",CX,560,190,Y,k,-.05,34);fit(c,s.name,CX,960,96,WH,back((t-.3)/.35) if t>.3 else .001)
            else: draw(c,t)
            won=t>s.h+.3 and t<s.h+2.2
            mon(c,"happy" if won and s.n!=2 and s.n!=6 else "watch",.8 if t>s.t0 else 0,285,650,.86,t,e,-20*abs(math.sin(t*8)) if won else 4*math.sin(t*2.2))
            rr(c,36,30,330,84,30);c.set_source_rgba(.17,.09,.03,.75);c.fill();text(c,f"LEVEL {s.n} / 10",201,72,46,Y,1,0,10)
        return D,f,s.v,s.tk,s.h,tuple(s.ev)
def intro():
    v=Track();v.say("Hello, human. I am the Mind Monkey.",.3);a=v.say("Behind me is my banana vault. Ten locks. Ten puzzles.",.3);v.say("Nobody has ever opened all ten.",.4);b=v.say("Give yourself one point for every lock you open. And be honest. I am watching you.",.35);v.say("Ready? Let's go!");D=v.end()+.4;B=bg("3B2F63","44376F")
    def f(c,t,e):
        c.set_source_surface(B);c.paint();vault(c,CX+60,590,min(360,360*back(t/.5)) if t<.5 else 360,0,.5*math.sin(t))
        if t<a: ttl(c,"CAN YOU BEAT","THE MONKEY?",1+.04*max(0,1-t/.3))
        elif t<b: ttl(c,"10 LOCKS","10 PUZZLES",back((t-a)/.3))
        else: ttl(c,"1 LOCK = 1 POINT","KEEP YOUR SCORE!",back((t-b)/.3))
        mon(c,"watch",.7*math.sin(t*.9),285,650,.86,t,e,4*math.sin(t*2.2))
    return D,f,v,[],D-.8,()
def l1():
    s=Lv(1,"WARM UP",("1FA7A0","27B8B0"));v=s.v;v.say("Easy one. Thirty two monkeys, and one is looking the wrong way.");s.hunt(11);v.say("Here! He is looking left.",.3);v.say("If you missed that one... are you awake? One point if you got it.");odd=(5,2)
    def d(c,t):
        q=t-s.h;pos=lambda i,j:(CX-620+155*(i+.5),330+172*(j+.5)-20)
        for i in range(8):
            for j in range(4): x,y=pos(i,j);hd(c,x,y-7*abs(math.sin(t*4+i*.5+j)) if q<0 else y,.205,look=-1 if (i,j)==odd else 1)
        if q<0: ttl(c,"ONE LOOKS THE WRONG WAY","FIND HIM!");bar(c,t-s.t0,s.h-s.t0)
        else:
            c.set_source_rgba(0,0,0,.55*sm(q/.2));c.paint();x,y=pos(*odd);R=165*back(q/.35);ell(c,x,y,R,R,Y,INK,11);hd(c,x,y+8,.42*max(.02,back(q/.35)),look=-1);ttl(c,"LOOKING LEFT!","LOCK 1 OPEN",back(q/.3))
    return s.done(d)
def cups(s,n,m,v0,vm,seed):
    r=random.Random(seed);X=[CX+(i-(n-1)/2)*(340 if n==3 else 295) for i in range(n)]
    while True:
        o=list(range(n));pl=[];mv=0;last=None;b0=r.randrange(n)
        for i in range(m):
            p=r.choice([(a,b) for a in range(n) for b in range(a+1,n) if (a,b)!=last]);last=p;a,b=o.index(p[0]),o.index(p[1]);pl.append((a,b,max(vm,v0-.018*i)));o[a],o[b]=o[b],o[a];mv+=b0 in(a,b)
        if o[b0]!=b0 and mv>=m*.45: break
    wr=next(i for i in range(n) if i!=b0);t=s.v.now+.5;s.show=s.v.now-.6;SW=[]
    for a,b,q in pl: SW.append((t,q,a,b));s.ev.append((t,"swish",q));t+=q+.05
    s.TS=t;s.v.now=t+.1
    def P_(t):
        q=list(range(n))
        for st,du,a,b in SW:
            if t<st: break
            if t<st+du:
                u=sm((t-st)/du);z=[(X[q[k]],0.) for k in range(n)];z[a]=(X[q[a]]+(X[q[b]]-X[q[a]])*u,math.sin(math.pi*u));z[b]=(X[q[b]]+(X[q[a]]-X[q[b]])*u,-math.sin(math.pi*u));return z
            q[a],q[b]=q[b],q[a]
        return [(X[q[k]],0.) for k in range(n)]
    def d(c,t,guess,rev,eat=9e9):
        c.rectangle(480,790,1500,400);c.set_source_rgb(*hx("2F8F6B"));c.fill();c.rectangle(480,790,1500,14);c.set_source_rgb(*hx("43B287"));c.fill();c.rectangle(480,990,1500,200);c.set_source_rgb(*hx("21694F"));c.fill();p=P_(t)
        for k in sorted(range(n),key=lambda k:p[k][1]):
            x,z=p[k];y=870+z*58;kk=1.06*(1+.12*z);up=(1-sm((t-s.show)/.4) if t<SW[0][0] else back((t-rev)/.3) if t>=rev else 0) if k==b0 else (sm((t-guess)/.25)*(1-sm((t-rev)/.25)) if k==wr else 0)
            c.save();c.translate(x,y+4);c.scale(140*kk,24);c.arc(0,0,1,0,7);c.restore();c.set_source_rgba(0,0,0,.25);c.fill()
            if k==b0 and up>.02 and t<eat: banana(c,x,y-38)
            cup(c,x,y-190*up,kk,0)
        if t>=s.TS:
            for q in range(n): text(c,"ABCD"[q],X[q],950,92,Y if t>=rev and q==o[b0] else WH,1,0,20)
    return d,"ABCD"[o[b0]],"ABCD"[o[wr]]
def l2():
    s=Lv(2,"DON'T LOSE THE BANANA",("E94F64","F0606F"));v=s.v;v.say("The banana is under this cup. Do not lose it.",.7);d0,ans,wr=cups(s,3,17,.62,.32,21);s.hunt(7);g=s.h+.2;v.say(f"I say, {wr}. Easy!",.3,at=g);rv=v.now+.2;v.say(f"What? It was {ans}?",.3,at=rv+.3);v.say("Okay. I let you win that one. Maybe.");s.ev.append((g+.6,"no",0));h0=s.h;s.h=rv;print("L2 answer",ans)
    def d(c,t):
        d0(c,t,g,rv)
        if t<s.TS: ttl(c,"FOLLOW THE BANANA","KEEP WATCHING..." if t>s.show+2 else "UNDER THIS CUP")
        elif t<g: ttl(c,"WHERE IS IT?","A, B OR C?");bar(c,t-s.TS,h0-s.TS)
        elif t<rv: ttl(c,"MONKEY SAYS "+wr,"...")
        else: ttl(c,"IT WAS "+ans+"!","LOCK 2 OPEN",back((t-rv)/.3));conf(c,t-rv)
    r=s.done(d);return (*r[:3],[h0-3,h0-2,h0-1],r[4],r[5])
def l3():
    s=Lv(3,"MEMORY LOCK",("2D7DD2","3C8BDD"));v=s.v;r=random.Random(77);its=r.sample(IT,8);gone=its[r.randrange(8)];rest=[i for i in its if i!=gone];r.shuffle(rest);v.say("Look at these eight things. You have seven seconds.",.1);a=s.t0;hid=v.now+4.6;v.say("One of them is leaving.",.4,at=hid);sh=v.now;v.say("Who is gone?");s.hunt(8);v.say(f"It was the {gone.lower()}!",.3);v.say("I ate it. I mean... it left, by itself.");print("L3 gone",gone)
    def d(c,t):
        panel(c,CX-620,245,1240,750);q=t-s.h
        if t<hid:
            for i,z in enumerate(its): item(c,z,CX-450+300*(i%4),440+340*(i//4),1.35*back((t-a-.05*i)/.3))
            ttl(c,"REMEMBER ALL 8!","");bar(c,t-a,hid-a)
        elif t<sh: text(c,"?",CX,620,430,Y,back((t-hid)/.3),0,40);ttl(c,"ONE IS LEAVING...","")
        else:
            for i,z in enumerate(rest): item(c,z,CX-450+300*(i%4)+(150 if i>3 else 0),440+340*(i//4),1.35*back((t-sh)/.3))
            if q<0: ttl(c,"WHO IS GONE?","");bar(c,t-sh,s.h-sh)
            else: rr(c,CX-620,245,1240,750,36);c.set_source_rgba(1,1,1,.82);c.fill();item(c,gone,CX,620,3*back(q/.35));ttl(c,"THE "+gone+"!","LOCK 3 OPEN",back(q/.3));conf(c,q)
    return s.done(d)
def l4():
    s=Lv(4,"FOUR BOMBS",("F0A030","F6AE45"));v=s.v;v.say("Five ropes. Four bombs. One banana.",.25);v.say("Which rope is safe? Choose well. I just cleaned this room.");n,M=5,10;r=random.Random(914)
    while True:
        o=list(range(n));st=[o[:]];prev=set()
        for _ in range(M):
            pr=list(range(n-1));r.shuffle(pr);us=set();sw=[];lim=r.choice([1,2,2])
            for i in pr:
                if i in us or i+1 in us or i in prev or len(sw)>=lim: continue
                sw.append(i);us|={i,i+1}
            sw=sw or [pr[0]]
            for i in sw:o[i],o[i+1]=o[i+1],o[i]
            prev=set(sw);st.append(o[:])
        goal=r.randrange(n);path=[z.index(goal) for z in st]
        if path[-1]!=path[0] and sum(a!=b for a,b in zip(path,path[1:]))>=5 and len(set(path))>=3: break
    X=[CX+(i-2)*225 for i in range(n)];y0,y1=345,880;end=path[-1];ans="ABCDE"[goal];s.hunt(15);v.say(f"Follow the red line. {ans}! That is the safe one.",.3);v.say("The others go boom. Sorry.");s.ev.append((s.h,"swish",1.5));print("L4 answer",ans)
    pt=lambda q,u:(lambda i,w:(X[st[i].index(q)]+(X[st[i+1].index(q)]-X[st[i].index(q)])*sm(w),y0+(y1-y0)*u))(min(M-1,int(u*M)),u*M-min(M-1,int(u*M)))
    def seg(c,q,u0,u1,col,wd):
        N=max(2,int((u1-u0)*M*14))
        for w_,cc in((wd+11,INK),(wd,col)):
            c.set_line_cap(C.LINE_CAP_BUTT);c.new_path()
            for i in range(N+1): c.line_to(*pt(q,u0+(u1-u0)*i/N))
            c.set_source_rgb(*cc);c.set_line_width(w_);c.stroke()
    G,c=surf();c.set_source_surface(s.B);c.paint()
    for i in range(M):
        qs=list(range(n));r.shuffle(qs)
        for q in qs: seg(c,q,max(0,i/M-.004),min(1,(i+1)/M+.004),hx("F4E3C1"),18)
    def d(c,t):
        c.set_source_surface(G);c.paint();q=t-s.h
        if q>0: seg(c,goal,0,max(.01,sm(q/1.5)),RED,22)
        for i in range(n):
            j=abs(math.sin(t*5-i*.7)) if q<0 else 0;text(c,"ABCDE"[i],X[i],292,84,Y if q>0 and i==goal else WH,1+.12*j,0,20)
            if i==end: c.save();c.translate(X[i],940-14*j);banana(c,0,0);c.restore()
            else: bomb(c,X[i]+(4*math.sin(t*38+i) if q<0 else 0),945)
        if q<0: ttl(c,"WHICH ROPE IS SAFE?","");bar(c,t-s.t0,s.h-s.t0,1040)
        else: ttl(c,"ROPE "+ans+"! LOCK 4 OPEN","",back(q/.3));conf(c,q-1.5)
    return s.done(d)
def l5():
    s=Lv(5,"BANANA TRAFFIC",("3A9BDC","49A8E6"));v=s.v;v.say("Count the bananas. Only the bananas!",.2);a=v.now;r=random.Random(8);nb,nc=13,10;k=["b"]*nb+["c"]*nc;r.shuffle(k);ob=[];ln=[]
    for i,z in enumerate(k):
        while True:
            t0=a+r.uniform(0,9.2);y=r.choice([345,480,615,750,885])
            if all(abs(t0-u)>.62 for u,y2 in ln if y2==y): break
        ln.append((t0,y));dr=1 if y in(345,615,885) else -1;ob.append((t0,y,dr,z,r.uniform(-.4,.4)))
    v.now=a+12.3;v.say("How many?");s.hunt(4);v.say("Thirteen bananas!",.3);v.say("If you counted the coconuts too, that is on you.",.3);v.say("Halfway! Five locks. How many points do you have?")
    def d(c,t):
        panel(c,CX-620,245,1240,750,hx("DFF3FF"));q=t-s.h;c.save();rr(c,CX-616,249,1232,742,34);c.clip()
        for t0,y,dr,z,ro in ob:
            u=(t-t0)/2.5
            if 0<u<1:
                x=CX+dr*(-760+1520*u);yy=y+14*math.sin(t*6+y)
                if z=="b": banana(c,x,yy,ro+.3*math.sin(t*4+t0))
                else: ell(c,x,yy,54,54,hx("7A4A25"),INK,9);[ell(c,x+a_,yy+b_,7,7,INK) for a_,b_ in((-14,-14),(12,-16),(0,6))]
        c.restore()
        if t<a+12: ttl(c,"COUNT THE BANANAS!","")
        elif q<0: text(c,"?",CX,620,430,Y,1,0,40);ttl(c,"HOW MANY?","");bar(c,t-a-12,s.h-a-12)
        else: text(c,"13",CX,620,430,Y,back(q/.35),0,40);ttl(c,"13 BANANAS!","LOCK 5 OPEN",back(q/.3));conf(c,q)
    return s.done(d)
def half():
    v=Track();v.say("Halftime! No points here. This one is just for fun.",.25);a=v.say("Say the colour, not the word. Out loud! Go!",.2);C_={"RED":"FF3B30","BLUE":"3D8BFF","GREEN":"35C759","YELLOW":"FFD60A","PINK":"FF6FC1","ORANGE":"FF9500"};r=random.Random(31);seq=[];lw=lc=None
    while len(seq)<14:
        x,y=r.choice(list(C_)),r.choice(list(C_))
        if x!=y and x!=lw and y!=lc and x!=lc and {x,y}!={"RED","ORANGE"}: seq.append((x,y));lw,lc=x,y
    t=v.now+.1;ts=[]
    for i in range(14): ts.append(t);t+=max(.68,1.25-.05*i)
    h=t;v.say("Stop! My brain is banana soup.",.3,at=h+.1);v.say("Okay. Back to the vault. Five locks left, and now it gets hard.");D=v.end()+.6;B=bg("5B3FA0","694EAE")
    def f(c,t,e):
        c.set_source_surface(B);c.paint();panel(c,CX-620,300,1240,600,hx("1C1C22"))
        if t<a: text(c,"HALFTIME!",CX,600,220,Y,back(t/.35),-.04,36);ttl(c,"NO POINTS, JUST FUN","")
        elif t<ts[0]: text(c,"BLUE",CX,600,330,hx(C_["RED"]),1,0,.1);ttl(c,"SAY THE COLOUR","NOT THE WORD!",back((t-a)/.3))
        elif t<h: i=max(j for j in range(14) if ts[j]<=t);x,y=seq[i];text(c,x,CX,600,330 if len(x)<6 else 270,hx(C_[y]),back((t-ts[i]+.1)/.22),0,.1);ttl(c,"SAY THE COLOUR",f"{i+1} / 14")
        else: text(c,"?!?!",CX,600,300,Y,back((t-h)/.3),.04,36);ttl(c,"HOW MANY DID YOU GET?","")
        mon(c,"shock" if h+.1<t<h+.1 else "watch",.8,285,650,.86,t,e,-20*abs(math.sin(t*6)) if ts[0]<t<h else 4*math.sin(t*2.2))
    return D,f,v,ts,h,()
def l6():
    s=Lv(6,"THE TRICKY SHOP",("2FA36B","3DB07A"));v=s.v;v.say("A banana and a coconut cost eleven coins together.",.35);b=v.say("The coconut costs ten coins more than the banana.",.35);e_=v.say("How much is the banana?");s.hunt(15);v.say("One coin? No! Nearly everybody says that.",.35);w=v.say("If the banana is one, then the coconut is eleven. That makes twelve.",.35);z=v.say("The banana is half a coin. The coconut is ten and a half. Together, eleven.",.3);v.say("My brain hurts too.");s.ev.append((s.h+.1,"no",0));h=s.h
    def it(c,x,y,kind):
        if kind=="b": c.save();c.translate(x,y);c.scale(1.5,1.5);banana(c,0,0);c.restore()
        else: ell(c,x,y,92,92,hx("7A4A25"),INK,11);[ell(c,x+a_,y+b_,11,11,INK) for a_,b_ in((-24,-24),(20,-26),(0,8))]
    def d(c,t):
        panel(c,CX-620,245,1240,750);x1,x2=CX-450,CX-60;it(c,x1,470,"b");text(c,"+",CX-255,470,130,Y);it(c,x2,470,"c");text(c,"=",CX+150,470,130,Y);text(c,"11",CX+390,470,190,WH,1,0,30)
        if t>b and t<w: it(c,CX-450,780,"c");text(c,"=",CX-255,780,130,Y);it(c,CX-20,780,"b");text(c,"+ 10",CX+320,780,170,WH,1,0,28)
        if t<h: ttl(c,"BANANA + COCONUT = 11","HOW MUCH IS THE BANANA?") if t>e_ else ttl(c,"BANANA + COCONUT = 11",""); 
        if e_<t<h: bar(c,t-e_,h-e_)
        if h<=t<z: ttl(c,"1 COIN?","NOPE!",back((t-h)/.3),hx("FF8A70"))
        if w<=t<z: text(c,"1",x1,780,170,hx("FF8A70"),1,0,28);text(c,"+",CX-255,780,130,Y);text(c,"11",x2,780,170,hx("FF8A70"),1,0,28);text(c,"= 12",CX+320,780,170,hx("FF8A70"),1,0,28)
        if t>=z: ttl(c,"HALF A COIN!","LOCK 6 OPEN",back((t-z)/.3));text(c,"0.5",x1,780,135,Y,1,0,26);text(c,"+",CX-255,780,120,Y);text(c,"10.5",x2,780,135,Y,1,0,28);text(c,"= 11",CX+320,780,170,Y,1,0,28);conf(c,t-z)
    return s.done(d)
def l7():
    s=Lv(7,"SOMETHING IS CHANGING",("9B59B6","A869C2"));v=s.v;v.say("This is my holiday house. Something in this picture is changing, very slowly.",.2);s.hunt(15);v.say("The door! It was brown. Now it is green.",.35);v.say("I painted it while you were staring at the banana.",.3);a=s.t0
    def sc(c,p):
        x,y=CX-480,245;K.scene(c,0,x,y,960,745);col=[u+(w-u)*p for u,w in zip(hx("8A5A33"),hx("2FA84F"))];c.rectangle(x+650,y+470,62,110);c.set_source_rgb(*col);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(8);c.stroke();ell(c,x+700,y+528,6,6,Y)
    def d(c,t):
        q=t-s.h;sc(c,sm((t-a-1)/(s.h-a-2)) if q<0 else (0 if int(q/.6)%2==0 and q<4.2 else 1))
        if q<0: ttl(c,"WHAT IS CHANGING?","");bar(c,t-a,s.h-a)
        else: ttl(c,"THE DOOR!","LOCK 7 OPEN",back(q/.3));c.new_path();c.save();c.translate(CX-480+681,245+525);c.scale(90,100);c.arc(0,0,1+.05*math.sin(t*9),0,7);c.restore();c.set_source_rgb(*Y);c.set_line_width(12);c.stroke()
    return s.done(d)
def l8():
    s=Lv(8,"NUMBER LOCK",("16324F","1B3B5C"));v=s.v;v.say("Two, six, twelve, twenty, thirty.",.3);v.say("What comes next?");s.hunt(16);v.say("Look at the jumps. Plus four. Plus six. Plus eight. Plus ten.",.3);z=v.say("So the next jump is twelve. Forty two!",.35);v.say("Only two locks left. I am getting nervous.");S_=[2,6,12,20,30]
    def d(c,t):
        for i in range(6):
            x=CX-520+208*i;last=i==5;k=back((t-s.t0-.35*i)/.3) if t<s.t0+3 else 1
            if k<=.02: continue
            c.save();c.translate(x,600);c.scale(k,k);rr(c,-88,-88,176,176,30);c.set_source_rgb(*(Y if last else WH));c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(10);c.stroke();c.restore();text(c,("42" if t>=z else "?") if last else str(S_[i]),x,600,100,WH if last else hx("FFFFFF"),k,0,18)
        if t>s.h:
            for i in range(5):
                tt=s.h+1.4+.85*i if i<4 else z
                if t>tt:
                    x=CX-520+208*i+104;c.new_path();c.arc(x,500,84,math.pi*1.12,math.pi*1.88);c.set_source_rgb(*RED);c.set_line_width(11);c.stroke();text(c,f"+{4+2*i}",x,372,72,hx("FF8A70"),back((t-tt)/.25),0,16)
        if t<s.h: ttl(c,"WHAT COMES NEXT?","");bar(c,t-s.t0,s.h-s.t0,860)
        elif t<z: ttl(c,"LOOK AT THE JUMPS","")
        else: ttl(c,"42!","LOCK 8 OPEN",back((t-z)/.3));conf(c,t-z)
    return s.done(d)
def l9():
    s=Lv(9,"WANTED",("33333D","3D3D49"));v=s.v;v.say("Somebody is stealing from the vault! Find the thief.",.3);t1=v.say("He wears a blue cap.",.25);t2=v.say("He wears glasses.",.25);t3=v.say("He is smiling.",.25);t4=v.say("And, he is looking left.");s.hunt(16);v.say("Got you! Hands up!",.35);v.say("Wait. That is my cousin Kevin. Kevin, we talked about this.")
    r=random.Random(12);nx,ny=9,4;cap=[hx("2F7FE0"),hx("E8432E"),None];odd=(2,2);ps={};bad=lambda q:q["cap"]==cap[0] and q["spec"] and q["mouth"]>0 and q["look"]<0
    for i in range(nx):
        for j in range(ny):
            while True:
                q=dict(cap=r.choice([cap[0],cap[0],cap[1],None]),spec=r.random()<.6,mouth=r.choice([1,1,-1]),look=r.choice([-1,1]))
                if not bad(q): break
            ps[i,j]=q
    ps[odd]=dict(cap=cap[0],spec=True,mouth=1,look=-1);ps[6,1]=dict(cap=cap[0],spec=True,mouth=1,look=1);ps[7,3]=dict(cap=cap[0],spec=True,mouth=-1,look=-1);ps[4,0]=dict(cap=cap[0],spec=False,mouth=1,look=-1);assert sum(map(bad,ps.values()))==1;pos=lambda i,j:(CX-630+140*(i+.5),345+168*(j+.5))
    def d(c,t):
        q=t-s.h
        for z,a in ps.items(): x,y=pos(*z);hd(c,x,y-(6*abs(math.sin(t*4+z[0]*.6+z[1])) if q<0 else 0),.19,**a)
        if q<0:
            ttl(c,"FIND THE THIEF!","");
            for i,(w,tt) in enumerate((("BLUE CAP",t1),("GLASSES",t2),("SMILING",t3),("LOOKS LEFT",t4))): fit(c,w,CX-480+320*i,190,54,Y,back((t-tt)/.3) if t>tt else .001,300)
            bar(c,t-s.t0,s.h-s.t0)
        else: c.set_source_rgba(0,0,0,.6*sm(q/.2));c.paint();x,y=pos(*odd);R=175*back(q/.35);ell(c,x,y,R,R,Y,INK,11);hd(c,x,y+14,.42*max(.02,back(q/.35)),**ps[odd]);ttl(c,"IT'S KEVIN!","LOCK 9 OPEN",back(q/.3))
    return s.done(d)
def l10():
    s=Lv(10,"FINAL BOSS",("6A4BC4","785ACF"));v=s.v;v.say("The last lock. Four cups. Top speed.",.3);v.say("Do not blink. Do not breathe. Okay, breathe a little.",.7);d0,ans,wr=cups(s,4,30,.48,.215,5);v.say("Now. Where is it?",at=s.TS+.1);s.hunt(6);h0=s.h;rv=s.h+.9;s.h=rv;v.say("It is...",at=h0+.1);v.say(f"{ans}!",.4,at=rv+.05);v.say("If you got that, you just opened the vault.",.3);print("L10 answer",ans)
    def d(c,t):
        d0(c,t,9e9,rv)
        if t<s.TS: ttl(c,"FINAL BOSS","4 CUPS, TOP SPEED")
        elif t<h0: ttl(c,"A, B, C OR D?","LOCK IT IN!");bar(c,t-s.TS,h0-s.TS)
        elif t<rv: ttl(c,"IT IS...","")
        else: ttl(c,"IT WAS "+ans+"!","ALL 10 LOCKS OPEN",back((t-rv)/.3));conf(c,t-rv)
    r=s.done(d);return (*r[:3],[h0-3,h0-2,h0-1],r[4],r[5])
def outro():
    v=Track();v.say("No! My bananas! They are escaping!",.4);a=v.say("Fine. Tell me your score.",.3);R=[("0 - 4","HUMAN",v.say("Zero to four. You are a normal human.",.25)),("5 - 7","CLEVER MONKEY",v.say("Five to seven. A clever monkey.",.25)),("8 - 9","GENIUS",v.say("Eight or nine. A genius. I do not like you.",.25)),("10","THE NEW MIND MONKEY",v.say("Ten out of ten? Then you are the new Mind Monkey.",.4))]
    b=v.say("Write your score in the comments. The true one.",.3);v.say("On Thursday, I will show you how your own eyes lie to you.",.3);v.say("Subscribe, so I can find you. Goodbye, human!");D=v.end()+3.5;B=bg("E8743B","F28349");r=random.Random(2);rain=[(r.uniform(480,1900),r.uniform(0,2.2),r.uniform(.8,1.5),r.uniform(-1,1)) for _ in range(46)]
    def f(c,t,e):
        c.set_source_surface(B);c.paint()
        if t<a: vault(c,CX+60,590,360,10,t*4)
        for x,o,sp,ro in rain:
            y=((t*420*sp-o*500)%1500)-150
            if t*420*sp>o*500: banana(c,x,y,ro+t*2)
        if t>=a and t<b:
            ttl(c,"WHAT IS YOUR SCORE?","")
            for i,(s,n,tt) in enumerate(R):
                if t>tt-.1:
                    k=back((t-tt+.1)/.3);c.save();c.translate(CX,300+185*i);c.scale(k,k);rr(c,-600,-72,1200,144,40);c.set_source_rgb(*WH);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(9);c.stroke();c.restore();text(c,s,CX-430,300+185*i,84,Y,k,0,20);fit(c,n,CX+150,300+185*i,72,WH,k,800)
        elif t<a: ttl(c,"YOU OPENED IT!","",1)
        else: ttl(c,"COMMENT YOUR SCORE!","NEXT: YOUR EYES LIE TO YOU",back((t-b)/.3))
        mon(c,"shock" if t<a else "watch",.6*math.sin(t),285,650,.86,t,e if t>=a else 0,-26*abs(math.sin(t*9)) if t<a else 4*math.sin(t*2.2))
    return D,f,v,[],D-1.6,((.1,"swish",.8),)
SEG=[intro,l1,l2,l3,l4,l5,half,l6,l7,l8,l9,l10,outro]
def fr(f,t,e): s,c=surf();f(c,t,e);s.flush();return cv2.cvtColor(np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4),cv2.COLOR_BGRA2RGB)
def make(i,out):
    D,f,v,tk,win,ev=SEG[i]();N=int(D*FPS);D=N/FPS;w=out[:-4]+".wav";P.audio(w,D,900+i*37,tk,min(win,D-1.3),ev)
    with wave.open(w) as q: m=np.frombuffer(q.readframes(q.getnframes()),np.int16)/32768.
    x=v.mix(m,.28);
    with wave.open(w,"wb") as q: q.setnchannels(1);q.setsampwidth(2);q.setframerate(SR);q.writeframes((np.clip(x,-1,1)*32000).astype("<i2").tobytes())
    e=v.env(D);p=subprocess.Popen(f"ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {FPS} -i - -c:v libx264 -preset veryfast -crf 20 -pix_fmt yuv420p {out}.tmp.mp4".split(),stdin=subprocess.PIPE)
    for k in range(N): p.stdin.write(fr(f,k/FPS,e[k]).tobytes())
    p.stdin.close();assert p.wait()==0;os.rename(out+".tmp.mp4",out)
if __name__=="__main__":
    if sys.argv[1]=="sheet":
        T=0;R=[]
        for i,g in enumerate(SEG):
            D,f,v,tk,win,ev=g();e=v.env(D);print(g.__name__,"start %d:%02d"%(T//60,T%60),"len",round(D,1),"win",round(win,1));T+=int(D*30)/30
            ts=(1.,D*.3,win-1.2 if win>4 else D*.5,win+1.1 if win<D-1.5 else D*.75,D-.5);R.append(np.hstack([cv2.resize(fr(f,max(0,t),e[int(t*30)]),(384,216),interpolation=cv2.INTER_AREA) for t in ts]))
        print("total %d:%02d"%(T//60,T%60));cv2.imwrite(sys.argv[2]+"1.png",cv2.cvtColor(np.vstack(R[:6]),cv2.COLOR_RGB2BGR));cv2.imwrite(sys.argv[2]+"2.png",cv2.cvtColor(np.vstack(R[6:]),cv2.COLOR_RGB2BGR))
    else: make(int(sys.argv[1]),sys.argv[2])
