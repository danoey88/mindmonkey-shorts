import sys,os,math,random,subprocess,wave
import numpy as np,cv2,cairocffi as C
import sprint as P
from sprint import *
from voice import Track,SR
LIL=hx("F28CF0")
def mon(c,mood,look,x,y,k,t,talk=0,dy=0):
    mk(c,mood,look,x,y,k,t,dy)
    if talk>.12 and mood!="shock":
        c.save();c.translate(x,y+dy*k);c.scale(k,k)
        if mood=="watch": ell(c,0,122,74,30,FACE)
        else: ell(c,0,138,104,54,FACE)
        ell(c,0,126,44+14*talk,10+40*talk,hx("7A1E1E"),INK,9)
        if talk>.4: ell(c,0,126+22*talk,26,11,hx("F0787A"))
        c.restore()
def hd(c,x,y,k,blink=0,cap=None,spec=0,**v):
    head(c,x,y,k,**v);c.save();c.translate(x,y);c.scale(k,k)
    if blink:
        for s in(-1,1): ell(c,s*80,-30,68,72,FACE);c.move_to(s*80-46,-24);c.line_to(s*80+46,-24);c.set_source_rgb(*INK);c.set_line_width(16);c.set_line_cap(C.LINE_CAP_ROUND);c.stroke()
    if cap:
        c.move_to(-205,-120);c.curve_to(-190,-300,190,-300,205,-120);c.close_path();c.set_source_rgb(*cap);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(14);c.stroke()
        c.move_to(60,-128);c.line_to(310,-128);c.set_line_width(44);c.set_line_cap(C.LINE_CAP_ROUND);c.stroke();c.move_to(64,-128);c.line_to(306,-128);c.set_source_rgb(*cap);c.set_line_width(22);c.stroke()
    if spec:
        for s in(-1,1): c.new_path();c.arc(s*82,-28,76,0,7);c.set_source_rgb(*INK);c.set_line_width(22);c.stroke()
        c.move_to(-8,-28);c.line_to(8,-28);c.stroke()
    c.restore()
def tag(c,s,y,t,t0,size=74,f=WH): text(c,s,540,y,size,f,back((t-t0)/.3)) if t>t0 else None
# 1 Mon 8am -------------------------------------------------- the spy never blinks
def spy():
    v=Track();v.say("Everybody blinks. Except the spy!");v.say("He never blinks. Find him, before I do!");h=9.6
    v.say("There! He was staring at you, the whole time. Creepy.",at=h+.25);v.say("Follow me. We catch the next one tomorrow!");D=v.end()+.35
    nx,ny=5,5;r=random.Random(11);cw=192;ch=162;k=.26;odd=(3,3);B=bg("E8743B","F28349")
    ps={(i,j):(60+cw*(i+.5)+r.uniform(-14,14),560+ch*(j+.5)-60+r.uniform(-12,12)) for i in range(nx) for j in range(ny)};per={q:(r.uniform(.85,1.35),r.uniform(0,1.2)) for q in ps}
    def f(c,t,e):
        c.set_source_surface(B);c.paint();q=t-h
        for z,(x,y) in ps.items():
            p,o=per[z];b=((t+o)%p)<.17 and z!=odd;hd(c,x,y-9*abs(math.sin(t*4+z[0]*.6+z[1])),k,b,look=.6*math.sin(t*1.3+z[0]+z[1]))
        if t<h:
            bar(c,t,h);title(c,"ONE NEVER BLINKS","FIND THE SPY!",1,punch(t)) if t<h-3 else title(c,"FOUND HIM?",str(3-int(min(2.99,t-h+3))))
        else:
            c.set_source_rgba(0,0,0,.6*sm(q/.2));c.paint();x,y=ps[odd];z=1+1.3*back(q/.35);R=350*k*z;x=min(x,W-R-20);ell(c,x,y,R,R,Y,INK,12);hd(c,x,y+10,k*z,0,cap=hx("33333D"),spec=0);title(c,"THE SPY!","NEVER BLINKED",back(q/.3))
        mon(c,"shock" if 0<q<.9 else "watch",0,540,1530,.5,t,e)
    return D,f,v,[h-3,h-2,h-1],h,()
# 2 Mon noon ------------------------------------------------- same size balls
def balls():
    v=Track();v.say("Which orange ball is bigger? Left, or right? Quick, pick one!");T=max(v.now+1.6,5.4)
    v.say("Now, watch this.",at=T-.1);t2=T+1.5;v.say("The same! My own eyes lied to me.",at=t2+.6);v.say("Which side fooled you?");D=v.end()+.4;B=bg("23513F","2A5E4A")
    def f(c,t,e):
        c.set_source_surface(B);c.paint();panel(c,60,480,960,640);p=sm((t-T-.3)/1.1);m=sm((t-t2)/.9);y0=770;xl=325+(540-85-325)*m;xr=800-(800-540-85)*m;R=78
        for x,n,ro,rr_ in((325,6,150,60),(800,8,112,23)):
            for i in range(n):
                a=i*2*math.pi/n+t*.35;q=1-p
                if q>.02: ell(c,x+ro*math.cos(a)*(1+p*.6),y0+ro*math.sin(a)*(1+p*.6),rr_*q,rr_*q,hx("7F9BB8"),INK,6)
        w=1+.03*math.sin(t*6) if t<T else 1
        for x in(xl,xr): ell(c,x,y0,R*w,R*w,hx("FF8A1F"),INK,9)
        if m>.98:
            c.set_dash([18,14]);c.set_line_width(7);c.set_source_rgb(*RED)
            for y in(y0-R-4,y0+R+4): c.move_to(180,y);c.line_to(900,y);c.stroke()
            c.set_dash([])
        if t<T: bar(c,t,T,418);title(c,"WHICH ORANGE BALL","IS BIGGER?",1,punch(t));text(c,"LEFT",325,1065,62,Y,1,0,18);text(c,"RIGHT",800,1065,62,Y,1,0,18)
        elif t<t2+.9: title(c,"WATCH...","")
        else: title(c,"SAME SIZE!","YOUR EYES LIED",back((t-t2-.9)/.3))
        mon(c,"shock" if t2+.4<t<t2+1. else "watch",math.sin(t*3) if t<T else 0,540,1405,.62,t,e)
    return D,f,v,[],t2+.9,((T+.2,"swish",1.2),)
# 3 Mon 7pm -------------------------------------------------- mind reader
def mind():
    v=Track();S_=[];v.say("I can read your mind.",.25);
    for a,b,c_,w in(("Think of a number, from one to ten.","THINK OF A","NUMBER 1-10",1.3),("Double it.","DOUBLE IT","x 2",1.5),("Add eight.","ADD EIGHT","+ 8",1.6),("Cut it in half.","CUT IT IN HALF","÷ 2",1.8),("Take away your first number.","TAKE AWAY YOUR","FIRST NUMBER",2.0)):
        S_.append((v.now,b,c_));v.say(a);v.wait(w)
    tw=v.now;v.say("You are thinking of...",.45);h=v.now;v.say("Four!",.3);v.say("Tell me how I did it. If you dare.");D=v.end()+.4;B=bg("3B2F63","44376F");st=[(random.Random(i).uniform(0,1080),random.Random(i+99).uniform(420,1500),random.Random(i+7).uniform(0,6)) for i in range(40)]
    def f(c,t,e):
        c.set_source_surface(B);c.paint();won=t>=h
        for i in range(7):
            R=((t*150+i*150)%1050);c.new_path();c.arc(540,1130,R,0,7);c.set_source_rgba(.95,.55,1,.28*(1-R/1050));c.set_line_width(26);c.stroke()
        for x,y,p in st: ell(c,x,y,5+4*math.sin(t*3+p),5+4*math.sin(t*3+p),Y)
        mon(c,"happy" if won else "watch",0,540,1180,1.0,t,e,8*math.sin(t*3))
        # turban
        c.save();c.translate(540,770+410-190+(8*math.sin(t*3)));ell(c,0,-30,235,110,hx("7B4FD0"),INK,10);ell(c,0,-90,170,80,hx("9268E6"),INK,10);ell(c,0,-40,44,54,Y,INK,9);ell(c,0,-40,20,27,RED);c.restore()
        if won: text(c,"4",540,1590,420,Y,back((t-h)/.35),0,44);title(c,"YOU ARE THINKING","OF FOUR!",back((t-h)/.3));confetti(c,t-h)
        elif t>=tw: title(c,"YOU ARE","THINKING OF...",back((t-tw)/.3))
        elif t<S_[0][0]: title(c,"I CAN READ","YOUR MIND",1,punch(t))
        else:
            q=[z for z in S_ if z[0]<=t][-1];i=S_.index(q);title(c,q[1],q[2],back((t-q[0]+.12)/.3))
            for j in range(5): ell(c,380+j*80,440,15,15,Y if j<=i else hx("6A5A9A"),INK,6)
    return D,f,v,[],h,()
# 4 Tue 8am -------------------------------------------------- wanted
def wanted():
    v=Track();v.say("Someone stole my banana! Help me!",.15);t1=v.say("He has a red cap.",.35);t2=v.say("He wears glasses.",.35);t3=v.say("And, he looks sad.");h=v.now+5.2
    v.say("Got him! But... where is my banana?",at=h+.2);v.say("The hunt continues. Follow me!");D=v.end()+.35
    r=random.Random(5);nx,ny=5,5;cap=[hx("E8432E"),hx("2F7FE0"),None];odd=(1,3);ps={}
    for i in range(nx):
        for j in range(ny):
            while True:
                q=dict(cap=r.choice([cap[0],cap[0],cap[1],None]),spec=r.random()<.55,mouth=r.choice([1,-1]))
                if not(q["cap"]==cap[0] and q["spec"] and q["mouth"]<0): break
            ps[i,j]=q
    ps[odd]=dict(cap=cap[0],spec=1,mouth=-1)
    # near misses so every clue matters
    ps[3,1]=dict(cap=cap[0],spec=1,mouth=1);ps[2,4]=dict(cap=cap[0],spec=0,mouth=-1);ps[4,2]=dict(cap=cap[1],spec=1,mouth=-1);ps[0,0]=dict(cap=cap[0],spec=1,mouth=1)
    assert sum(1 for q in ps.values() if q["cap"]==cap[0] and q["spec"] and q["mouth"]<0)==1
    B=bg("2D7DD2","3C8BDD");pos=lambda i,j:(60+192*(i+.5),600+158*(j+.5)-20);k=.235
    def f(c,t,e):
        c.set_source_surface(B);c.paint();q=t-h
        for z,a in ps.items(): x,y=pos(*z);hd(c,x,y-8*abs(math.sin(t*4+z[0]*.7+z[1]*.5)),k,look=.7*math.sin(t+z[0]+z[1]*2),**a)
        if t<h:
            title(c,"WHO STOLE","MY BANANA?",1,punch(t)) if t<h-3 else title(c,"FOUND HIM?",str(3-int(min(2.99,t-h+3))))
            rr(c,70,410,940,96,30);c.set_source_rgba(.17,.09,.03,.75);c.fill()
            for i,(s,tt) in enumerate((("RED CAP",t1),("GLASSES",t2),("SAD",t3))): text(c,s,[230,560,855][i],458,56,Y,back((t-tt)/.3) if t>tt else .001,0,14)
            bar(c,t,h,1385)
        else:
            c.set_source_rgba(0,0,0,.6*sm(q/.2));c.paint();x,y=pos(*odd);z=1+1.4*back(q/.35);R=370*k*z;x=max(x,R+20);ell(c,x,y,R,R,Y,INK,12);hd(c,x,y+12,k*z,**ps[odd]);title(c,"GOT HIM!","RED CAP, GLASSES, SAD",back(q/.3))
        mon(c,"shock" if t<1.6 else "happy" if 0<q<1.2 else "watch",0,540,1560,.46,t,e)
    return D,f,v,[h-3,h-2,h-1],h,()
# 5 Tue noon ------------------------------------------------- green ball that is not there
def green():
    v=Track();v.say("Stare at the cross. Do not move your eyes.");v.wait(3.);a=v.say("Do you see a green ball? It is not real.");v.wait(1.6);v.say("Keep staring, and the pink ones disappear.");v.wait(3.);T=v.now;v.say("Now look around. There is no green ball. Only a gap!");v.say("Your brain painted it.");D=v.end()+.5
    G=np.zeros((230,230,4),np.uint8);yy,xx=np.mgrid[:230,:230];al=np.clip(1-np.hypot(xx-115,yy-115)/112,0,1);al=al*al*(3-2*al)*.95
    for i,q in enumerate((LIL[2],LIL[1],LIL[0])): G[...,i]=(q*al*255).astype(np.uint8)
    G[...,3]=(al*255).astype(np.uint8);disc=C.ImageSurface.create_for_data(bytearray(G.tobytes()),C.FORMAT_ARGB32,230,230,920)
    def f(c,t,e):
        c.set_source_rgb(.74,.74,.74);c.paint();g=int(t*10)%12 if t<T+1 else int(t*2)%12
        for i in range(12):
            if i==g: 
                if t>T+1: x,y=540+330*math.sin(i*math.pi/6),880-330*math.cos(i*math.pi/6);c.new_path();c.arc(x,y,70,0,7);c.set_source_rgb(*RED);c.set_line_width(8);c.set_dash([16,12]);c.stroke();c.set_dash([])
                continue
            c.set_source_surface(disc,540+330*math.sin(i*math.pi/6)-115,880-330*math.cos(i*math.pi/6)-115);c.paint()
        c.set_source_rgb(0,0,0);c.set_line_width(12)
        for a_,b_ in((34,0),(0,34)): c.move_to(540-a_,880-b_);c.line_to(540+a_,880+b_);c.stroke()
        if t<a: title(c,"STARE AT THE +","DON'T MOVE YOUR EYES",1,1+.05*max(0,1-t/.35))
        elif t<T: title(c,"SEE A","GREEN BALL?",1,1,hx("7BE07B"))
        else: title(c,"IT'S NOT THERE!","ONLY A GAP",back((t-T)/.3))
        mon(c,"shock" if T+.2<t<T+1.2 else "watch",0,540,1580,.42,0.5,e)
    return D,f,v,[],T,()
# 6 Tue 7pm -------------------------------------------------- the 3 minute riddle
def riddle():
    v=Track();v.say("Three monkeys eat three bananas, in three minutes.",.3);a=v.say("How long do nine monkeys need, for nine bananas?");h=v.now+4.6
    v.say("Nine minutes? Wrong!",at=h+.1);b=v.say("Each monkey eats one banana, in three minutes. All together!");v.say("So, still three minutes. Be honest, what did you say?");D=v.end()+.4;B=bg("2FA36B","3DB07A")
    def f(c,t,e):
        c.set_source_surface(B);c.paint();n=3 if t<a else 9;panel(c,70,470,940,790)
        for i in range(n):
            x=230+310*(i%3);y=(800 if n==3 else 590+250*(i//3));kk=.33 if n==3 else .24;g=back((t-a-.04*i)/.3) if n==9 else 1;ch=.5+.5*math.sin(t*11+i)
            hd(c,x-20,y,kk*max(.01,g),blink=0,look=1);
            if t<b+1.6 or n==3: c.save();c.translate(x+58*kk/.24*.9,y+42*kk/.24+4*ch);c.rotate(-.5);c.scale(.62*kk/.24*max(.01,g),.62*kk/.24*max(.01,g));banana(c,0,0);c.restore()
        if t<a: title(c,"3 MONKEYS, 3 BANANAS","3 MINUTES",1,punch(t))
        elif t<h: title(c,"9 MONKEYS, 9 BANANAS","HOW LONG?",back((t-a)/.3));bar(c,t-a,h-a,1330)
        elif t<b: title(c,"9 MINUTES?","WRONG!",back((t-h)/.3),None,hx("FF8A70"))
        else: title(c,"STILL","3 MINUTES!",back((t-b)/.3));confetti(c,t-b)
        mon(c,"happy" if t>b+4 else "watch",0,540,1560,.46,t,e)
    return D,f,v,[h-3,h-2,h-1],b,((h+.1,"no",0),)
# 7 Wed 8am -------------------------------------------------- slow change
def scene(c,p,x=60,y=480,w=960,h_=760):
    c.save();rr(c,x,y,w,h_,36);c.clip();c.set_source_rgb(*hx("A9DDF5"));c.paint()
    ell(c,x+150,y+130,70,70,hx("FFD23A"),INK,8)
    for a,b,s in((430,120,1.),(760,170,.8)):
        for u,q in((-50,38),(0,54),(52,40)): ell(c,x+a+u*s,y+b,q*s,q*s*.8,WH)
    ell(c,x+230,y+720,460,240,hx("7CC36A"),INK,8);ell(c,x+800,y+760,420,230,hx("5FAE55"),INK,8)
    def box(a,b,ww,hh,f): c.rectangle(x+a,y+b,ww,hh);c.set_source_rgb(*f);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(8);c.stroke()
    box(560,370,240,210,hx("F6E3BE"));c.move_to(x+530,y+376);c.line_to(x+680,y+250);c.line_to(x+830,y+376);c.close_path()
    a_,b_=hx("E8432E"),hx("2F7FE0");c.set_source_rgb(*[u+(w_-u)*p for u,w_ in zip(a_,b_)]);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(8);c.stroke()
    box(650,470,62,110,hx("8A5A33"));box(585,430,46,46,hx("9FD8FF"));box(735,430,46,46,hx("9FD8FF"))
    box(210,430,38,150,hx("8A5A33"));ell(c,x+229,y+370,105,100,hx("2FA84F"),INK,8)
    for a,b in((190,350),(262,336),(236,410)): ell(c,x+a,y+b,15,15,RED,INK,5)
    c.save();c.translate(x+430,y+610);c.scale(.95,.95);banana(c,0,0);c.restore();ell(c,x+870,y+640,46,46,hx("FF9A2E"),INK,8);hd(c,x+110,y+640,.27)
    c.restore();rr(c,x,y,w,h_,36);c.set_source_rgb(*INK);c.set_line_width(10);c.stroke()
def change():
    v=Track();v.say("Something in this picture is changing. Right now!");v.say("Look very carefully.");h=11.
    v.say("The roof! It was red. Now, it is blue!",at=h+.2);v.say("Did you catch it? Tell me the truth.");D=v.end()+.45;B=bg("9B59B6","A869C2")
    def f(c,t,e):
        c.set_source_surface(B);c.paint();q=t-h
        scene(c,sm((t-.8)/(h-1.6)) if q<0 else (0 if int(q/.55)%2==0 and q<3.3 else 1))
        if q<0: bar(c,t,h);title(c,"SOMETHING IS","CHANGING...",1,punch(t)) if t<h-3 else title(c,"SEE IT YET?",str(3-int(min(2.99,t-h+3))))
        else:
            title(c,"THE ROOF!","RED TO BLUE",back(q/.3));c.new_path();c.save();c.translate(740,800);c.scale(200,120);c.arc(0,0,1.02+.04*math.sin(t*9),0,7);c.restore();c.set_source_rgb(*Y);c.set_line_width(14);c.stroke()
        mon(c,"shock" if 0<q<1 else "watch",0,540,1530,.5,t,e)
    return D,f,v,[h-3,h-2,h-1],h,()
# 8 Wed noon ------------------------------------------------- stepping feet
def feet():
    v=Track();v.say("Are these two walking? Left, right, left, right.");v.wait(1.4);T=v.now;v.say("Now I take away the lines.");t2=v.now;v.say("They were gliding together, all the time!");v.say("The stripes tricked your brain.");D=v.end()+.5;B=bg("16324F","1B3B5C");w=44
    def f(c,t,e):
        c.set_source_surface(B);c.paint();X,Z,PW,PH=60,480,960,620;c.save();rr(c,X,Z,PW,PH,36);c.clip();p=sm((t-T-.4)/.9);c.set_source_rgb(.62,.62,.62);c.paint()
        for i in range(0,24):
            if i%2: c.rectangle(X+i*w,Z,w,PH);c.set_source_rgba(0,0,0,1-p);c.fill()
            else: c.rectangle(X+i*w,Z,w,PH);c.set_source_rgba(1,1,1,1-p);c.fill()
        tr=PW-4*w;s=(t*125)%(2*tr);x=X+(s if s<tr else 2*tr-s)
        for y,col in((Z+180,hx("FFE94D")),(Z+380,hx("14206B"))): c.rectangle(x,y,4*w,74);c.set_source_rgb(*col);c.fill()
        c.restore();rr(c,X,Z,PW,PH,36);c.set_source_rgb(*INK);c.set_line_width(10);c.stroke()
        if t<T: title(c,"ARE THEY","WALKING?",1,punch(t))
        elif t<t2: title(c,"WATCH...","")
        else: title(c,"NOPE! GLIDING","TOGETHER",back((t-t2)/.3))
        mon(c,"shock" if t2<t<t2+.8 else "watch",math.sin(t*2) if t<T else 0,540,1405,.62,t,e)
    return D,f,v,[],t2,((T+.3,"swish",1.),)
# 9 Wed 7pm -------------------------------------------------- say the colour
def stroop():
    v=Track();v.say("Say the colour, not the word. Out loud! Go!");C_={"RED":"FF3B30","BLUE":"3D8BFF","GREEN":"35C759","YELLOW":"FFD60A","PINK":"FF6FC1","ORANGE":"FF9500"};r=random.Random(3);n=12;seq=[];lw=lc=None
    while len(seq)<n:
        a,b=r.choice(list(C_)),r.choice(list(C_))
        if a!=b and a!=lw and b!=lc and a!=lc and not(set((a,b))=={"RED","ORANGE"}): seq.append((a,b));lw,lc=a,b
    t=v.now+.1;ts=[]
    for i in range(n): ts.append(t);t+=max(.72,1.2-.05*i)
    h=t;v.say("Stop! Did you say the word? Me too!",at=h+.1);v.say("How many did you get right?");D=v.end()+.4;B=bg("33333D","3D3D49");print("stroop colours:",[b for a,b in seq])
    def f(c,t,e):
        c.set_source_surface(B);c.paint();panel(c,70,560,940,480,hx("1C1C22"))
        if t<ts[0]:
            title(c,"SAY THE COLOUR","NOT THE WORD!",1,punch(t));text(c,"BLUE" if t<1.6 else "RED",540,800,250,hx(C_["RED"] if t<1.6 else C_["GREEN"]),1+.04*math.sin(t*8),0,0.1)
        elif t<h:
            i=max(j for j in range(n) if ts[j]<=t);a,b=seq[i];text(c,a,540,800,210 if len(a)>5 else 250,hx(C_[b]),back((t-ts[i]+.1)/.22),0,.1);title(c,"SAY THE COLOUR",f"{i+1} / {n}")
            bar(c,t-ts[0],h-ts[0],470)
        else: title(c,"HOW MANY","DID YOU GET?",back((t-h)/.3));text(c,"? / 12",540,800,220,Y,back((t-h-.2)/.3) if t>h+.2 else .001);confetti(c,t-h)
        mon(c,"happy" if t>h+2 else "watch",0,540,1405,.62,t,e,-16*abs(math.sin(t*5)) if ts[0]<t<h else 0)
    return D,f,v,ts,h,()
ALL=dict(mon1_spy=spy,mon2_balls=balls,mon3_mind=mind,tue1_wanted=wanted,tue2_green=green,tue3_riddle=riddle,wed1_change=change,wed2_feet=feet,wed3_colour=stroop)
def fr(f,t,e): s,c=surf();f(c,t,e);s.flush();return cv2.cvtColor(np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4),cv2.COLOR_BGRA2RGB)
def make(n,out):
    D,f,v,tk,win,ev=ALL[n]();w=out[:-4]+".wav";P.audio(w,D,sum(map(ord,n)),tk,min(win,D-1.2),ev)
    with wave.open(w) as q: m=np.frombuffer(q.readframes(q.getnframes()),np.int16)/32768.
    sf_=v.mix(m)
    with wave.open(w,"wb") as q: q.setnchannels(1);q.setsampwidth(2);q.setframerate(SR);q.writeframes((np.clip(sf_,-1,1)*32000).astype("<i2").tobytes())
    e=v.env(D);p=subprocess.Popen(f"ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {FPS} -i - -i {w} -af loudnorm=I=-14:TP=-1.5 -ar 44100 -c:v libx264 -preset medium -crf 23 -maxrate 2000k -bufsize 4000k -pix_fmt yuv420p -c:a aac -b:a 160k -shortest -movflags +faststart {out}.tmp.mp4".split(),stdin=subprocess.PIPE)
    for i in range(int(D*FPS)): p.stdin.write(fr(f,i/FPS,e[i]).tobytes())
    p.stdin.close();assert p.wait()==0;os.rename(out+".tmp.mp4",out);os.remove(w)
if __name__=="__main__":
    if sys.argv[1]=="sheet":
        R=[]
        for n in ALL:
            D,f,v,tk,win,ev=ALL[n]();e=v.env(D);R.append(np.hstack([cv2.resize(fr(f,t,e[int(t*30)]),(180,320),interpolation=cv2.INTER_AREA) for t in(0,D*.18,D*.4,win-1,win+.5,D-.3)]));print(n,"len",round(D,1),"reveal",round(win,1))
        cv2.imwrite(sys.argv[2],cv2.cvtColor(np.vstack([np.hstack(R[i:i+2]+([R[0]*0] if len(R[i:i+2])<2 else [])) for i in range(0,9,2)]),cv2.COLOR_RGB2BGR))
    else: make(sys.argv[1],sys.argv[2])
