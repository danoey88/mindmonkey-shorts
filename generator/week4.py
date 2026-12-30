"ten games for Thu 31 Dec. python3 week4.py sheet out.png [names] | week4.py <name> out.mp4"
import week3 as Q
from week3 import *
def star(c,x,y,r,f,w=9):
    c.new_path()
    for i in range(10): a=-math.pi/2+i*math.pi/5;q=r if i%2==0 else r*.46;c.line_to(x+q*math.cos(a),y+q*math.sin(a))
    c.close_path();c.set_source_rgb(*f);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(w);c.set_line_join(C.LINE_JOIN_ROUND);c.stroke()
def item(c,k,x,y,z=1.):
    c.save();c.translate(x,y);c.scale(z,z)
    if k=="b": bn(c,0,0,1.05)
    if k=="a": ell(c,0,0,60,57,RED,INK,9);c.move_to(0,-50);c.line_to(9,-84);c.set_source_rgb(*BR2);c.set_line_width(11);c.stroke();ell(c,32,-74,23,11,GR,INK,6)
    if k=="o": ell(c,0,0,60,60,hx("FF8A1F"),INK,9);ell(c,-18,-20,12,9,hx("FFC27A"))
    if k=="c": ell(c,0,0,64,62,hx("7A4A25"),INK,9);[ell(c,u,w,8,10,INK) for u,w in((-16,-14),(14,-16),(0,10))]
    if k=="s": star(c,0,4,74,Y)
    if k=="h": c.new_path();c.move_to(0,62);c.curve_to(-110,-10,-62,-88,0,-34);c.curve_to(62,-88,110,-10,0,62);c.close_path();c.set_source_rgb(*hx("FF5C8A"));c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(9);c.stroke()
    if k=="n": crescent(c,0,0,.8,.4,hx("FFF1A8"))
    if k=="k": hd(c,0,8,.27)
    if k=="g":
        c.rectangle(-58,-34,116,94);c.set_source_rgb(*hx("3A8DFF"));c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(9);c.stroke();c.rectangle(-13,-34,26,94);c.set_source_rgb(*RED);c.fill()
        for s in(-1,1): ell(c,s*24,-50,24,15,RED,INK,7)
    c.restore()
def cd(c,t,h,a,b): title(c,a,b,1,punch(t)) if t<h-3 else title(c,"FOUND IT?",str(3-int(min(2.99,t-h+3))))
# 1 odd one: tongue
def tongue():
    v=Track();v.say("One monkey is being rude! He is sticking out his tongue.",.15);v.say("Catch him, before he stops!");h=9.4;v.say("Got you! So rude.",at=h+.2);v.say("How fast did you find him?");D=v.end()+.4
    nx,ny=6,6;odd=(4,3);r=random.Random(31);B=B2("1F8A70","27997E");ps={(i,j):(60+160*(i+.5)+r.uniform(-9,9),520+158*(j+.5)+r.uniform(-9,9)) for i in range(nx) for j in range(ny)};k=.215
    def tg(c,x,y,k): c.save();c.translate(x,y);c.scale(k,k);rr(c,-30,132,60,72,28);c.set_source_rgb(*hx("FF6F91"));c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(13);c.stroke();c.restore()
    def f(c,t,e):
        paint(c,B);q=t-h
        for z,(x,y) in ps.items():
            y-=13*abs(math.sin(t*4.4+z[0]*.8+z[1]*.5));hd(c,x,y,k,look=.8*math.sin(t*1.7+z[0]*2+z[1]))
            if z==odd: tg(c,x,y,k)
        if t<h: bar(c,t,h);cd(c,t,h,"WHO IS","BEING RUDE?")
        else: c.set_source_rgba(0,0,0,.62*sm(q/.2));c.paint();z=reveal(t,h);x,y=640,980;ell(c,x,y,330*z,330*z,Y,INK,12);hd(c,x,y-10,.95*z);tg(c,x,y-10,.95*z);title(c,"GOT YOU!","SO RUDE",z)
        mon(c,"shock" if 0<q<.8 else "watch",0,540,1690,.34,t,e)
    return D,f,v,[h-3,h-2,h-1],h,()
# 2 memory: two swapped
def swap():
    v=Track();v.say("Nine things. Remember where they are!",.1);a=max(v.now+2.6,5.6);v.say("Two of them swapped places. Which two?",at=a+.5);h=a+6.6;v.say("The apple, and the star!",at=h+.1);v.say("Did you catch both?");D=v.end()+.4;B=B2("6C5CE7","7C6DF0")
    A=list("bskaognch");i1,i2=A.index("a"),A.index("s");Z=A[:];Z[i1],Z[i2]=Z[i2],Z[i1]
    P0=[(230+310*(i%3),640+265*(i//3)) for i in range(9)]
    def f(c,t,e):
        paint(c,B);S_=A if t<a+.35 else Z
        for i,(x,y) in enumerate(P0):
            hot=t>h and i in(i1,i2);panel(c,x-140,y-122,280,244,Y if hot else hx("FFF4DF"));k=back((t-.05-i*.05)/.3) if t<1 else 1;item(c,S_[i],x,y+4,max(.01,k)*1.12*(1+(.09*math.sin(t*10) if hot else 0)))
            if t>h and not hot: rr(c,x-140,y-122,280,244,36);c.set_source_rgba(.1,.05,.2,.5);c.fill()
        u=t-a
        if 0<u<.9:
            w=490*(sm(u/.3) if u<.3 else 1-sm((u-.45)/.4))
            for x in(50,1030-w): c.rectangle(x,490,w,810);c.set_source_rgb(*hx("B3263B"));c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(10);c.stroke()
        if t<a: title(c,"REMEMBER","THE PLACES!",1,punch(t));bar(c,t,a)
        elif t<h: title(c,"WHICH TWO","SWAPPED?",reveal(t,a));bar(c,t-a,h-a)
        else: title(c,"APPLE + STAR","DID YOU GET BOTH?",reveal(t,h))
        mon(c,"happy" if t>h else "watch",math.sin(t*2),540,1560,.48,t,e)
    return D,f,v,[h-3,h-2,h-1],h,((a,"swish",.8),)
# 3 Shepard tables
def tables():
    v=Track();v.say("Two tables. Which top is longer? Red, or blue?",.2);v.wait(1.7);T=v.now;v.say("Watch. I move the red one.");t2=max(v.now,T+2.6);v.say("They are exactly the same!",at=t2);v.say("I measured it twice.");D=v.end()+.4;B=B2("C98B2B","D69A3B")
    u=(112,-336);w=210;L=math.hypot(*u);th=math.atan2(-u[1],u[0]);z=(-w*math.cos(th),-w*math.sin(th))
    p1=[(0,0),(w,0),(w+u[0],u[1]),u];p2=[(0,0),(L,0),(L+z[0],z[1]),z];o1=(120,1010);o2=(640,960)
    R=lambda p,a:(p[0]*math.cos(a)-p[1]*math.sin(a),p[0]*math.sin(a)+p[1]*math.cos(a))
    # rotating the first top by th puts u on the x axis and w below it; the second top is that same shape moved
    q=[R(p,th) for p in p1];ctr=lambda s:(sum(x for x,_ in s)/4,sum(y for _,y in s)/4);qc,pc=ctr(q),ctr(p2);qs=sorted((round(x-qc[0]),round(y-qc[1])) for x,y in q);assert all(abs(a-b)<2 for s,m in zip(qs,sorted((round(x-pc[0]),round(y-pc[1])) for x,y in p2)) for a,b in zip(s,m)),(qs,)
    def poly(c,s,f,al=1,lw=10): c.new_path();[c.line_to(*p) for p in s];c.close_path();c.set_source_rgba(*f,al);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(lw);c.set_line_join(C.LINE_JOIN_ROUND);c.stroke()
    def tab(c,s,o,f,dk):
        s=[(x+o[0],y+o[1]) for x,y in s];c.set_line_cap(C.LINE_CAP_BUTT)
        for i in(3,2,0,1):
            x,y=s[i];x+=(16 if i in(0,3) else -16);c.rectangle(x-13,y,26,150);c.set_source_rgb(*dk);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(7);c.stroke()
        c.new_path();[c.line_to(*p) for p in(s[0],s[1],(s[1][0],s[1][1]+30),(s[0][0],s[0][1]+30))];c.close_path();c.set_source_rgb(*dk);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(8);c.stroke();poly(c,s,f)
    def f(c,t,e):
        paint(c,B);panel(c,50,480,980,760,hx("FFF4DF"));tab(c,p1,o1,hx("F2604E"),hx("A83325"));tab(c,p2,o2,hx("4C93F0"),hx("2456A6"))
        p=sm((t-T-.5)/1.7)
        if t>T+.3:
            c1=ctr(p1);c2=ctr(p2);cx=(o1[0]+c1[0])*(1-p)+(o2[0]+c2[0])*p;cy=(o1[1]+c1[1])*(1-p)+(o2[1]+c2[1])*p-90*math.sin(math.pi*p);poly(c,[(cx+x,cy+y) for x,y in(R((a-c1[0],b-c1[1]),th*p) for a,b in p1)],hx("FFE14D"),.8)
        if t<T: bar(c,t,T);title(c,"WHICH TABLE TOP","IS LONGER?",1,punch(t))
        elif t<t2: title(c,"WATCH...","")
        else: title(c,"SAME SIZE!","SAME SHAPE!",reveal(t,t2))
        mon(c,"shock" if t2<t<t2+.8 else "watch",math.sin(t*2),540,1510,.54,t,e)
    return D,f,v,[],t2,((T+.5,"swish",1.4),)
# 4 Munker balls
def munker():
    v=Track();v.say("What colour are these balls? Say it!",.2);v.wait(1.9);T=v.now;v.say("Are you sure? I remove the stripes.");t2=max(v.now,T+2.4);v.say("They are all the same! Every single one.",at=t2);v.say("Send this to a friend, and watch them argue.");D=v.end()+.4;B=B2("1E1E2A","262635")
    CO=[hx("E8245C"),hx("16B04A"),hx("2B49E8")];X,Z,PW,PH=60,480,960,660;s=11;bl=hx("F6D3A0");P0=[(220,650),(540,650),(860,650),(220,960),(540,960),(860,960)];kj=[0,1,2,2,0,1]
    def f(c,t,e):
        paint(c,B);p=sm((t-T-.4)/1.4);al=1-p;c.save();rr(c,X,Z,PW,PH,36);c.clip();c.set_source_rgb(.93,.93,.93);c.paint()
        for i in range(PH//s+1): c.rectangle(X,Z+i*s,PW,s);c.set_source_rgba(*CO[i%3],al);c.fill()
        for (x,y),j in zip(P0,kj):
            y+=0;ell(c,x,y,122,122,bl);c.save();c.new_path();c.arc(x,y,123,0,7);c.clip()
            for i in range(PH//s+1):
                if i%3==j: c.rectangle(X,Z+i*s,PW,s);c.set_source_rgba(*CO[j],al);c.fill()
            c.restore()
        c.restore();rr(c,X,Z,PW,PH,36);c.set_source_rgb(*WH);c.set_line_width(8);c.stroke()
        if t<T: bar(c,t,T);title(c,"WHAT COLOUR","ARE THESE BALLS?",1,punch(t))
        elif t<t2: title(c,"WATCH...","")
        else: title(c,"ALL THE SAME!","EVERY ONE",reveal(t,t2))
        mon(c,"shock" if t2<t<t2+.8 else "watch",math.sin(t*2),540,1440,.6,t,e)
    return D,f,v,[],t2,((T+.4,"swish",1.2),)
# 5 New Year fireworks count
def fire():
    v=Track();v.say("Happy New Year! Count only the gold fireworks!",.1);r=random.Random(17);n=7;ks=["g"]*n+["p"]*6+["b"]*5;r.shuffle(ks);t0=v.now+.15;S_=[(k,t0+i*.42,[190,540,890][(i*2+r.randrange(2))%3]+r.uniform(-70,70),r.uniform(610,1120)) for i,k in enumerate(ks)];assert sum(k=="g" for k,*_ in S_)==n
    le=S_[-1][1]+1.5;v.say("How many gold ones?",at=le);h=le+2.8;v.say("Seven! Lucky number.",at=h+.1);v.say("Happy twenty twenty seven, from Mind Monkey!");D=v.end()+.5;CO=dict(g=hx("FFD23A"),p=hx("FF5CA8"),b=hx("4FB4FF"));B=B2("101538","151B45");sk=[(r.uniform(0,1080),r.uniform(430,1400),r.uniform(0,6)) for _ in range(45)];bd=[(i*120,r.uniform(130,330)) for i in range(9)]
    def burst(c,x,y,u,col,R=215):
        q=1-(1-u)**3
        for j in range(2):
            for i in range(14 if j==0 else 9): a=i*2*math.pi/(14 if j==0 else 9)+j*.2;d=R*q*(1 if j==0 else .55);k=max(0,1-u)**.6;ell(c,x+d*math.cos(a),y+d*math.sin(a)+90*u*u,15*k+1,15*k+1,col)
        c.set_source_rgba(1,1,1,max(0,.6-u*4));c.new_path();c.arc(x,y,70,0,7);c.fill()
    def f(c,t,e):
        paint(c,B);[ell(c,x,y,3+2*math.sin(t*3+p),3+2*math.sin(t*3+p),WH) for x,y,p in sk]
        for x,z in bd:
            c.rectangle(x,1640-z,120,z+400);c.set_source_rgb(*hx("060818"));c.fill()
            for a in range(3):
                for b in range(int(z//60)): c.rectangle(x+20+a*32,1660-z+b*60,16,26);c.set_source_rgb(*(hx("FFE9A0") if (a*7+b*3+int(x))%4 else hx("1A2048")));c.fill()
        for k,s,x,y in S_:
            u=(t-s)/1.25
            if 0<u<1: burst(c,x,y,u,CO[k])
        if t<t0: title(c,"COUNT ONLY","THE GOLD ONES!",1,punch(t));text(c,"READY?",540,820,190,Y,1+.05*math.sin(t*9),0,26)
        elif t<le: title(c,"COUNT ONLY","THE GOLD ONES!")
        elif t<h: title(c,"HOW MANY?",str(3-int(min(2.99,(t-le)/(h-le)*3))),reveal(t,le));[text(c,s,[230,540,850][i],860,210,Y,reveal(t,le+i*.1)) for i,s in enumerate(("6","7","8"))]
        else: title(c,"SEVEN!","HAPPY 2027!",reveal(t,h));[burst(c,[200,540,880,320,760,540][i],[640,560,680,1000,1040,820][i],((t-h)/1.4+i*.17)%1,[CO["g"],CO["p"],CO["b"]][i%3]) for i in range(6)];text(c,"2027",540,860,300,Y,reveal(t,h+.5),0,34)
        mon(c,"happy" if t>h else "watch",math.sin(t*2),540,1600,.5,t,e)
    return D,f,v,[],h,()
# 6 fruit maths
def fruit():
    b,a=5,3;assert 3*b==15 and 2*a+b==11 and b+a*a==14
    v=Track();v.say("Three bananas make fifteen.",.2);a1=v.say("Two apples and a banana, eleven.",.2);a2=v.say("So, what is this? Careful!",.1);h=v.now+4.6;v.say("Fourteen! Not twenty four.",at=h+.1);g=v.say("Multiply first. Then add.");v.say("Who said twenty four? I did.");D=v.end()+.4;B=B2("D6457A","E3578A")
    rows=[(0,"b+b+b=15"),(a1,"a+a+b=11"),(a2,"b+axa=?")]
    def f(c,t,e):
        paint(c,B)
        for i,(s,q) in enumerate(rows):
            k=back((t-s+.1)/.3) if t>s-.1 else 0
            if i==0: k=1
            if k<=0: continue
            y=610+265*i;c.save();c.translate(540,y);c.scale(k,k);panel(c,-490,-118,980,236,Y if i==2 else hx("FFF4DF"))
            if i==2 and t>g: rr(c,-226,-96,428,192,40);c.set_source_rgba(*GR,.45);c.fill()
            for j,z in enumerate(("b+b+b=" if i==0 else q[:-2] if i==1 else q[:-1])):
                x=-398+j*126
                if z in"ab": item(c,z,x,12 if z=="a" else 4,.98 if z=="a" else .74)
                else: text(c,{"x":"×"}.get(z,z),x,0,96,WH,1,0,15)
            text(c,("15","11","14" if t>h else "?")[i],385,0,136,GR if i==2 and t>h else RED if i==2 else WH,reveal(t,h) if i==2 and t>h else 1,0,20);c.restore()
        if t<h: title(c,"ONLY 1 IN 5","GETS THIS" ,1,punch(t)) if False else title(c,"CAN YOU","SOLVE THIS?",1,punch(t));bar(c,t,h)
        else: title(c,"IT'S 14!","NOT 24",reveal(t,h))
        mon(c,"shock" if 0<t-h<.8 else "watch",0,540,1575,.48,t,e)
    return D,f,v,[h-3,h-2,h-1],h,()
# 7 count triangles
def tri():
    top=(540,520);bx=[150,410,670,930];yb,ym=1190,880;m=lambda x:top[0]+(x-top[0])*(ym-top[1])/(yb-top[1])
    T_=[(i,j,z) for z in(0,1) for i in range(4) for j in range(i+1,4)];assert len(T_)==12
    v=Track();v.say("How many triangles do you see?",.2);v.say("Count them all. Even the big ones.");h=v.now+6.;v.say("Watch. I show you every one.",at=h);s0=h+1.7;n=.36;v.say("Twelve! Did you get twelve?",at=s0+12*n+.1);w=s0+12*n;D=v.end()+.5;B=B2("16526B","1D6280")
    def f(c,t,e):
        paint(c,B);panel(c,60,470,960,770,hx("FFF4DF"));k=int((t-s0)/n)
        if 0<=k<12: i,j,z=T_[k];y=ym if z==0 else yb;g=(lambda x:m(x)) if z==0 else (lambda x:x);c.new_path();c.move_to(*top);c.line_to(g(bx[i]),y);c.line_to(g(bx[j]),y);c.close_path();c.set_source_rgb(*[Y,hx("7BE07B"),hx("FF9AC0"),hx("8CC8FF")][k%4]);c.fill()
        c.set_source_rgb(*INK);c.set_line_width(13);c.set_line_cap(C.LINE_CAP_ROUND)
        for x in bx: c.move_to(*top);c.line_to(x,yb)
        c.move_to(bx[0],yb);c.line_to(bx[3],yb);c.move_to(m(bx[0]),ym);c.line_to(m(bx[3]),ym);c.stroke()
        if t<h: bar(c,t,h);title(c,"HOW MANY","TRIANGLES?",1,punch(t))
        elif t<w: title(c,"COUNTING...",str(max(0,min(12,k+1))))
        else: title(c,"12 TRIANGLES!","DID YOU GET IT?",reveal(t,w))
        mon(c,"happy" if t>w else "watch",math.sin(t*2),540,1510,.54,t,e)
    return D,f,v,[h-3,h-2,h-1],w,()
# 8 one true sign
def boxes():
    S_=[lambda p:p==0,lambda p:p!=1,lambda p:p!=0];ok=[p for p in range(3) if sum(s(p) for s in S_)==1];assert ok==[1]
    v=Track();v.say("Three boxes. One banana.",.2);a=v.say("But only one sign tells the truth!",.2);v.say("Where is my banana? A, B, or C?");h=v.now+6.4;v.say("It is in B!",at=h+.1);g=v.say("Then A lies, B lies, and only C is true.");v.say("Did you crack it?");D=v.end()+.4;B=B2("2FA36B","3DB07A");SG=[("BANANA","IS HERE"),("BANANA IS","NOT HERE"),("BANANA IS","NOT IN A")]
    def f(c,t,e):
        paint(c,B)
        for i in range(3):
            y=590+262*i;won=i==1 and t>h;panel(c,60,y-112,960,224,hx("FFF4DF"));o=sm((t-h)/.4) if i==1 else 0
            c.save();c.translate(205,y+26+4*math.sin(t*5+i));c.rectangle(-85,-52,170,118);c.set_source_rgb(*hx("B9763B"));c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(9);c.stroke();c.save();c.translate(-95,-52);c.translate(0,-14*o);c.rotate(-.16*o);c.rectangle(0,-32,190,34);c.set_source_rgb(*hx("D08D4C"));c.fill_preserve();c.set_source_rgb(*INK);c.stroke();c.restore();text(c,"ABC"[i],0,10,92,Y,1,0,16) if not won else None;c.restore();bn(c,205,y+34,max(.01,1.15*reveal(t,h+.25)),.12*math.sin(t*8)) if won else None
            for q,s in enumerate(SG[i]): text(c,s,620,y-42+q*86,78,WH,1,0,15)
            if t>g+.2: text(c,"TRUE" if i==2 else "LIE",925,y-62,64,GR if i==2 else RED,reveal(t,g+.2+i*.5),-.1,14)
        if t<a: title(c,"WHERE IS","MY BANANA?",1,punch(t))
        elif t<h: title(c,"ONLY 1 SIGN","IS TRUE!",reveal(t,a) if t<a+.4 else 1);bar(c,t,h)
        else: title(c,"IT'S IN","BOX B!",reveal(t,h))
        mon(c,"happy" if t>h else "watch",-.8 if t<h else 0,540,1590,.46,t,e)
    return D,f,v,[h-3,h-2,h-1],h,()
# 9 reaction test
def react():
    v=Track();v.say("Pause the video, when the screen turns green!",.1);g1=v.now+2.35;v.say("Too slow? Last chance. Get ready.",at=g1+2.);g2=v.now+1.55;h=g2+2.;v.say("What was your best time? Tell me!",at=h+.1);v.say("Mine is zero point two. I am a monkey.");D=v.end()+.4;A_=B2("B3263B","BF3247");G_=B2("1FA84A","2BB658");N_=B2("33333D","3D3D49")
    def f(c,t,e):
        s=g1 if g1<=t<g1+1.9 else g2 if g2<=t<h else None
        if s is not None:
            paint(c,G_);u=t-s;title(c,"PAUSE NOW!","");text(c,f"{u:.2f}",540,820,340,WH,1,0,34);text(c,"SECONDS",540,1040,96,Y,1,0,18);r_="GENIUS MONKEY" if u<.3 else "FAST!" if u<.5 else "NOT BAD" if u<.8 else "SLEEPY MONKEY";text(c,r_,540,1190,84,WH,1,0,18)
        elif t<h:
            paint(c,A_);title(c,"PAUSE WHEN IT","TURNS GREEN!",1,punch(t));k=1+.04*math.sin(t*8);ell(c,540,870,215*k,215*k,hx("E8432E"),INK,16);text(c,"WAIT...",540,870,110,WH,1,0,20)
        else: paint(c,N_);title(c,"WHAT WAS","YOUR TIME?",reveal(t,h));[text(c,a,540,590+i*150,82,[hx("7BE07B"),Y,WH,hx("FF8A70")][i],reveal(t,h+.2+i*.15),0,16) for i,a in enumerate(("UNDER 0.30  GENIUS","UNDER 0.50  FAST","UNDER 0.80  NOT BAD","OVER 0.80  SLEEPY"))]
        mon(c,"shock" if s else "happy" if t>h else "watch",0,540,1530,.52,t,e)
    return D,f,v,[],h,()
# 10 read numbers as letters
def leet():
    L=["Y0UR BR41N","C4N R34D","NUMB3R5","45 L3TT3R5"];M=dict(zip("0134 5".replace(" ",""),"OIEAS"));A=["".join(M.get(z,z) for z in s) for s in L];assert A==["YOUR BRAIN","CAN READ","NUMBERS","AS LETTERS"],A
    v=Track();v.say("Can you read this? You have five seconds!",.1);h=v.now+4.6;v.say("Your brain can read, numbers as letters.",at=h+.1);v.say("Easy? Then write me a comment, like this!");D=v.end()+.4;B=B2("2D4FA3","385BB3")
    def f(c,t,e):
        paint(c,B);panel(c,60,480,960,740,hx("14141C"));c.select_font_face("Poppins",C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD);c.set_font_size(140)
        for i,s in enumerate(L):
            y=600+i*165;w=c.text_extents(s)[4];x=540-w/2;k=min(1,860/w);c.save();c.translate(540,y);c.scale(k,k);c.translate(-540,-y)
            for j,z in enumerate(s):
                on=t>h+.25+(i*10+j)*.045 and A[i][j]!=z;q=A[i][j] if on else z;c.move_to(x,y+50+(6*math.sin(t*5+j+i) if t<h else 0));c.set_source_rgb(*(hx("7BE07B") if on else Y if z.isdigit() else WH));c.show_text(q);x+=c.text_extents(z)[4]
            c.restore()
        if t<h: bar(c,t,h);title(c,"CAN YOU","READ THIS?",1,punch(t))
        else: title(c,"YOU READ IT!","SMART BRAIN",reveal(t,h))
        mon(c,"happy" if t>h else "watch",math.sin(t*2),540,1490,.55,t,e)
    return D,f,v,[h-3,h-2,h-1],h,()
# 11 a monkey hiding among coconuts
def coco():
    v=Track();v.say("Forty eight coconuts. And one monkey, hiding!",.15);v.say("Look for his little ears!",at=4.4);h=9.2;v.say("Found you! Nice costume.",at=h+.2);v.say("How many seconds did you need?");D=v.end()+.4;nx,ny=7,7;odd=(2,4);r=random.Random(77);B=B2("2AA5C9","3BB3D5");P_={(i,j):(75+155*i+r.uniform(-10,10),535+142*j+r.uniform(-10,10),r.uniform(-.5,.5)) for i in range(nx) for j in range(ny)}
    def nut(c,x,y,k,w,m=0):
        c.save();c.translate(x,y);c.rotate(w);c.scale(k,k)
        if m: [(ell(c,q*60,-8,20,22,hx("7A4A25"),INK,8),ell(c,q*62,-7,9,11,FACE)) for q in(-1,1)]
        ell(c,0,0,64,62,hx("7A4A25"),INK,9)
        for a in(-.9,-.2,.5): c.move_to(-46*math.cos(a),-50*math.sin(a)+6);c.line_to(-30*math.cos(a),-40*math.sin(a)+6);c.set_source_rgb(*hx("9A6538"));c.set_line_width(6);c.stroke()
        [ell(c,u,z,8,10,INK) for u,z in((-16,-14),(14,-16),(0,10))];c.restore()
    def f(c,t,e):
        paint(c,B);q=t-h
        for z,(x,y,a) in P_.items(): nut(c,x,y+5*math.sin(t*3+x),.86,a*.4+.16*math.sin(t*2.6+y),z==odd)
        if t<h: bar(c,t,h);cd(c,t,h,"48 COCONUTS","1 IS A MONKEY!")
        else: c.set_source_rgba(0,0,0,.62*sm(q/.2));c.paint();z=reveal(t,h);ell(c,540,930,330*z,330*z,Y,INK,12);nut(c,540,930,3.3*z,.1*math.sin(t*6),1);title(c,"FOUND YOU!","NICE COSTUME",z)
        mon(c,"shock" if 0<q<.8 else "watch",0,540,1690,.34,t,e)
    return D,f,v,[h-3,h-2,h-1],h,()
# 12 one star has six points
def stars():
    v=Track();v.say("All these stars have five points. Except one!",.15);v.say("They keep spinning. Good luck!",at=4.6);h=9.8;v.say("Six points! Right here.",at=h+.2);v.say("This one was hard. Did you get it?");D=v.end()+.4;nx,ny=6,7;odd=(4,2);r=random.Random(9);B=B2("4B2E83","573993");P_={(i,j):(90+180*i+r.uniform(-10,10),535+142*j+r.uniform(-8,8),r.uniform(0,6),r.choice([-1,1])*r.uniform(.5,.9)) for i in range(nx) for j in range(ny)}
    def st(c,x,y,R,n,a,f):
        c.new_path()
        for i in range(2*n): w=a+i*math.pi/n;q=R if i%2==0 else R*.5;c.line_to(x+q*math.cos(w),y+q*math.sin(w))
        c.close_path();c.set_source_rgb(*f);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(9);c.set_line_join(C.LINE_JOIN_ROUND);c.stroke()
    def f(c,t,e):
        paint(c,B);q=t-h
        for z,(x,y,a,w) in P_.items(): st(c,x,y,64,6 if z==odd else 5,a+w*t,Y)
        if t<h: bar(c,t,h);cd(c,t,h,"ONE STAR HAS","6 POINTS!")
        else: c.set_source_rgba(0,0,0,.62*sm(q/.2));c.paint();z=reveal(t,h);ell(c,540,930,330*z,330*z,hx("3A8DFF"),INK,12);st(c,540,930,240*z,6,t*.5,Y);[text(c,str(i+1),540+275*math.cos(t*.5+i*math.pi/3),930+275*math.sin(t*.5+i*math.pi/3),76,WH,reveal(t,h+.4+i*.14),0,16) for i in range(6)];title(c,"6 POINTS!","DID YOU GET IT?",z)
        mon(c,"happy" if q>.3 else "watch",0,540,1700,.33,t,e)
    return D,f,v,[h-3,h-2,h-1],h,()
K.ALL.clear();K.ALL.update(thu_a_tongue=tongue,thu_b_munker=munker,thu_c_fruit=fruit,thu_d_swap=swap,thu_e_react=react,thu_f_tables=tables,thu_g_tri=tri,thu_h_boxes=boxes,thu_i_leet=leet,thu_j_fire=fire,thu_k_coco=coco,thu_l_stars=stars)
if __name__=="__main__":
    if sys.argv[1]=="sheet":
        R=[]
        for n in (sys.argv[3:] or ALL):
            D,f,v,tk,win,ev=ALL[n]();e=v.env(D);R.append(np.hstack([cv2.resize(fr(f,t,e[int(t*30)]),(220,391),interpolation=cv2.INTER_AREA) for t in(.3,D*.35,win-1,win+.9,D-.3)]));print(n,"len",round(D,1),"win",round(win,1))
        if len(R)%2: R.append(R[0]*0)
        cv2.imwrite(sys.argv[2],cv2.cvtColor(np.vstack([np.hstack(R[i:i+2]) for i in range(0,len(R),2)]),cv2.COLOR_RGB2BGR))
    else: make(sys.argv[1],sys.argv[2])
