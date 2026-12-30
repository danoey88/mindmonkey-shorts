"""thirty different ideas for Fri 1 Jan 2027. Every one is its own concept and ends by explaining WHY.
python3 week5.py sheet out.png [names] | week5.py <name> out.mp4"""
import week4 as Q
from week4 import *
pop=lambda u,d=0.: max(.001,back((u-d)/.3)) if u>d else .001
def ln(c,a,b,x,y,col=INK,w=12): c.move_to(a,b);c.line_to(x,y);c.set_source_rgb(*col);c.set_line_width(w);c.set_line_cap(C.LINE_CAP_ROUND);c.stroke()
def tx(c,s,x,y,z=90,col=WH,k=1.,r=0,o=None): text(c,str(s),x,y,z,col,k,r,o or max(10,z*.17))
def BG(st,a,b):
    if st=="ray": return bg(a,b)
    s,c=surf();c.set_source_rgb(*hx(a));c.paint();c.set_source_rgb(*hx(b))
    if st=="dot": [(c.new_path(),c.arc(60+120*i+(j%2)*60,60+104*j,20,0,7),c.fill()) for i in range(10) for j in range(19)]
    if st=="diag":
        for i in range(-20,12,2): c.move_to(i*110,1920);c.line_to(i*110+110,1920);c.line_to(i*110+2030,0);c.line_to(i*110+1920,0);c.close_path();c.fill()
    if st=="grid":
        c.set_line_width(4);[(c.move_to(i*90,0),c.line_to(i*90,1920)) for i in range(13)];[(c.move_to(0,i*90),c.line_to(1080,i*90)) for i in range(22)];c.stroke()
    if st=="fade": g=C.LinearGradient(0,0,0,1920);g.add_color_stop_rgb(0,*hx(a));g.add_color_stop_rgb(1,*hx(b));c.set_source(g);c.paint()
    if st=="wave":
        for j in range(0,12,2):
            c.new_path();c.move_to(0,j*170);[c.line_to(x,j*170+45*math.sin(x/110.)) for x in range(0,1100,20)];[c.line_to(x,(j+1)*170+45*math.sin(x/110.)) for x in range(1080,-20,-20)];c.close_path();c.fill()
    return s
def G(B,sc,pos=(540,1590,.46)):
    "sc: (words split by |, extra wait, title a, title b, draw(c,t,u,L), flags q=countdown r=reveal p=party n=no title)"
    B=BG(*B);v=Track();S_=[];tk=[];win=None
    for w,x,a,b,d,fl in sc:
        t0=v.now
        for s in w.split("|"):
            if s: v.say(s.strip())
        v.wait(x);S_.append((t0,v.now,a,b,d,fl))
        if "q" in fl: tk=[v.now-3,v.now-2,v.now-1]
        if "r" in fl and win is None: win=t0
    D=v.now+.35
    def f(c,t,e):
        t0,t1,a,b,d,fl=[z for z in S_ if z[0]<=t][-1];u=t-t0;L=t1-t0;paint(c,B);d(c,t,u,L)
        if "n" not in fl: title(c,a,b,1 if t0==0 else pop(u,-.12),punch(t) if t0==0 else None)
        if "q" in fl: bar(c,u,L)
        if "p" in fl: confetti(c,u)
        mon(c,"shock" if "r" in fl and u<.8 else "happy" if "p" in fl or "h" in fl else "watch",.9*math.sin(t*1.6),pos[0],pos[1],pos[2],t,e)
    return D,f,v,tk,win or D-2,()
R_=random.Random(2027);CR=hx("FFF4DF");BL=hx("3A8DFF");PK=hx("FF6FA8");GN=hx("35C759")
prime=lambda n:n>1 and all(n%i for i in range(2,int(n**.5)+1))
def y2027():
    assert [n for n in range(2027,2040) if prime(n)]==[2027,2029,2039];dv=[2,3,5,7,11,13,17,19,23]
    def big(c,t,u,L): tx(c,"2027",540,800,330,Y,1+.03*math.sin(t*6));[burst_(c,x,y,(t/1.5+q)%1,k) for x,y,q,k in((200,560,0,PK),(880,600,.4,BL),(540,1130,.7,Y))]
    def tr(c,t,u,L):
        tx(c,"2027",540,560,210,Y)
        for i,d in enumerate(dv):
            x,y=230+310*(i%3),780+185*(i//3);k=pop(u,i*L/11);tx(c,f"÷ {d}",x,y,92,WH,k)
            if u>i*L/11+.45: ln(c,x-100,y+38,x+100,y-38,RED,16)
    def nx(c,t,u,L): [tx(c,s,540,640+i*220,190,[Y,WH,WH][i],pop(u,i*.8)) for i,s in enumerate(("2027","2029","2039"))]
    return G(("fade","1A1446","6A2C8C"),[("Happy New Year! But is twenty twenty seven a special number?",.1,"IS 2027","SPECIAL?",big,""),("Try to divide it. By two? By three? By seven?|Nothing fits!",.8,"CAN YOU","DIVIDE IT?",tr,""),("It is a prime number! Only one, and itself, can divide it.",.2,"IT'S A PRIME!","A PRIME YEAR",big,"rp"),("The next prime years are twenty twenty nine, and twenty thirty nine.",.3,"PRIME YEARS","ARE RARE",nx,"h")])
def burst_(c,x,y,u,col): [ell(c,x+190*(1-(1-u)**3)*math.cos(i*.449),y+190*(1-(1-u)**3)*math.sin(i*.449)+60*u*u,12*(1-u)+1,12*(1-u)+1,col) for i in range(14)]
def hering():
    def d(ray):
        def g(c,t,u,L):
            panel(c,60,470,960,800,WH);c.save();c.rectangle(66,476,948,788);c.clip();a=ray if ray!=2 else max(0,1-u/1.)
            if a>0:
                for i in range(30): w=i*math.pi/30;c.move_to(540-900*math.cos(w),870-900*math.sin(w));c.line_to(540+900*math.cos(w),870+900*math.sin(w))
                c.set_source_rgba(.1,.12,.35,a);c.set_line_width(5);c.stroke()
            for y in(770,970): ln(c,60,y,1020,y,RED,16)
            c.restore()
        return g
    return G(("diag","0E6E75","14828A"),[("Look at the two red lines. Are they bent, or straight?",2.4,"ARE THE RED","LINES BENT?",d(1),"q"),("Watch. I take the other lines away.|Perfectly straight!",.4,"PERFECTLY","STRAIGHT!",d(2),"r"),("The fan of lines looks like depth, so your brain bends the red ones.",.4,"YOUR BRAIN SEES","DEPTH",d(1),"")],(250,1600,.45))
def months():
    M="JAN FEB MAR APR MAY JUN JUL AUG SEP OCT NOV DEC".split();n=[31,28,31,30,31,30,31,31,30,31,30,31]
    def g(m):
        def d(c,t,u,L):
            for i in range(12):
                x,y=60+246*(i%4),470+270*(i//3 if 0 else i//4);on=(m==1 and n[i]==31) or (m==2 and u>i*.13) ;panel(c,x,y,226,240,Y if on else CR);c.rectangle(x+5,y+5,216,60);c.set_source_rgb(*RED);c.fill();tx(c,M[i],x+113,y+36,48);tx(c,n[i] if m==1 and on else "28" if m==2 and on else "?" if m else "",x+113,y+152,96,WH,1.)
        return d
    return G(("dot","2B7A4B","338A56"),[("Seven months have thirty one days.",.3,"7 MONTHS HAVE","31 DAYS",g(1),""),("So, how many months have twenty eight days?",3.6,"HOW MANY","HAVE 28?",g(0),"q"),("All twelve! Every month has a twenty eighth day.",.3,"ALL 12!","NOT JUST ONE",g(2),"rp"),("The question never said, only twenty eight. Read slowly!",.4,"READ THE QUESTION","SLOWLY",g(2),"")])
def sleeper():
    P_={(i,j):(120+210*i+R_.uniform(-12,12),545+150*j+R_.uniform(-8,8),R_.uniform(.9,1.4),R_.uniform(0,1.3)) for i in range(5) for j in range(6)};o=(3,4)
    def z_(c,x,y,t): [tx(c,"Z",x+50+i*26,y-60-i*34-10*math.sin(t*3+i),40+i*12,WH) for i in range(3)]
    def d(c,t,u,L):
        for z,(x,y,p,q) in P_.items(): hd(c,x,y-(0 if z==o else 9*abs(math.sin(t*4+q*5))),.25,z==o or (t+q)%p<.3,look=math.sin(t*1.5+q*4))
    def r(c,t,u,L): d(c,t,u,L);c.set_source_rgba(0,0,0,.6);c.paint();k=pop(u);ell(c,540,900,320*k,320*k,BL,INK,12);hd(c,540,920,.92*k,1);z_(c,660,760,t)
    return G(("wave","5B3E99","66479F"),[("They all blink. But one of them is fast asleep!",.2,"WHO IS","ASLEEP?",d,""),("Find the one who never opens his eyes.",4.4,"FIND THE","SLEEPER",d,"q"),("Shh! Here he is.",.5,"SHHH!","HERE HE IS",r,"r"),("Our eyes chase things that move. He stayed still, so you missed him.",.3,"EYES CHASE","MOVEMENT",r,"")],(540,1660,.38))
def ball_(c,x,y,r,f,sh=.18): ell(c,x,y,r,r,f,INK,10);ell(c,x-r*.35,y-r*.35,r*.22,r*.16,[min(1,q+.25) for q in f])
def venus():
    P_=[("MERCURY",hx("A9A29A"),75,"1ST FROM SUN"),("VENUS",hx("F0B45A"),110,"2ND"),("EARTH",hx("3A8DFF"),115,"3RD")]
    def d(m):
        def g(c,t,u,L):
            ell(c,-60,880,330+8*math.sin(t*4),330+8*math.sin(t*4),hx("FFB52E"),hx("FF7A1F"),26)
            for i,(n,col,r,o) in enumerate(P_):
                x,y=[430,670,900][i],[640,900,1160][i];k=1+(.12*math.sin(t*7) if m and i==1 else 0);ball_(c,x,y,r*k,col)
                if m and i==1: c.new_path();c.arc(x,y,r*1.3,0,7);c.set_source_rgba(1,.75,.3,.4+.2*math.sin(t*5));c.set_line_width(34);c.stroke()
                tx(c,n,x,y+r+56,60,Y if m and i==1 else WH)
            if m: tx(c,"465 °C",800,530,120,RED if 0 else hx("FF8A3D"),pop(u,.4))
        return g
    return G(("fade","070A1E","1B1F4A"),[("Which planet is the hottest? Mercury is closest to the sun.",3.4,"WHICH PLANET","IS HOTTEST?",d(0),"q"),("But the answer is Venus!",.7,"VENUS!","NOT MERCURY",d(1),"r"),("Its thick air traps the heat, like a blanket that never comes off.",.4,"THICK AIR","TRAPS HEAT",d(1),"")],(540,1610,.42))
def eleven():
    assert 23*11==253 and 45*11==495 and 72*11==792
    def e(a,s,b): return lambda c,t,u,L: (panel(c,90,520,900,280,CR),tx(c,f"{a}{b} × 11",540,660,170,Y),tx(c,a,300,1040,260,WH,pop(u,.6)),tx(c,s,540,1040,260,GN,pop(u,1.7)),tx(c,b,780,1040,260,WH,pop(u,.6)),tx(c,f"{a}+{b}",540,1230,90,GN,pop(u,1.5)))
    def q(c,t,u,L): panel(c,90,620,900,300,CR);tx(c,"72 × 11",540,770,190,Y);tx(c,"?",540,1110,260,RED,1+.05*math.sin(t*7))
    return G(("grid","1F3B2D","2B4D3C"),[("Multiply by eleven, in one second. Here is the trick.",.2,"× 11 IN","1 SECOND!",lambda c,t,u,L:q(c,t,u,L) if 0 else (panel(c,90,620,900,300,CR),tx(c,"23 × 11",540,770,190,Y)),""),("Twenty three. Pull the two and the three apart.|Put their sum in the middle. Five!",.5,"ADD THEM IN","THE MIDDLE",e(2,5,3),""),("Your turn! Seventy two, times eleven.",3.6,"YOUR TURN!","72 × 11",q,"q"),("Seven hundred and ninety two!",.8,"792!","YOU DID IT",e(7,9,2),"rp"),("If the middle is ten or more, carry the one.",.4,"SUM OVER 9?","CARRY THE 1",e(7,9,2),"")],(830,1610,.44))
def ponzo():
    def d(m):
        def g(c,t,u,L):
            panel(c,60,470,960,810,hx("8FC1E8"));c.rectangle(65,720,950,555);c.set_source_rgb(*hx("B98B5A"));c.fill();a=1-sm((u-1.6)/.6) if m==1 else 1
            for i in range(11): y=735+540*(i/10)**1.7;w=70+ (y-735)*.86;ln(c,540-w,y,540+w,y,hx("5E3E22"),8+20*(i/10))
            for s in(-1,1): ln(c,540+s*48,725,540+s*500,1270,hx("4A4A55"),16)
            p=sm((u-.3)/1.1) if m==1 else 0
            y2=1140-(1140-860)*p
            for y in((800,y2)): c.rectangle(540-120,y-24,240,48);c.set_source_rgb(*Y);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(9);c.stroke()
        return g
    return G(("ray","A04A2C","AD5838"),[("Two yellow bars, on a railway. Which one is longer?",2.8,"WHICH BAR","IS LONGER?",d(0),"q"),("I slide the bottom one up. They match!",1.,"SAME LENGTH!","NO TRICKS",d(1),"r"),("The rails say, far away. So your brain makes the top bar bigger.",.4,"FAR AWAY =","MUST BE BIG",d(0),"")])
def snail():
    h=0;dd=0
    while True:
        dd+=1;h+=3
        if h>=10: break
        h-=2
    assert dd==8
    def well(c,t,z,lab=None):
        c.rectangle(200,520,480,760);c.set_source_rgb(*hx("4B5563"));c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(12);c.stroke();c.rectangle(270,520,340,700);c.set_source_rgb(*hx("1F2937"));c.fill()
        for i in range(0,11,2): y=1200-i*66;ln(c,690,y,730,y,WH,8);tx(c,f"{i} m",810,y,50)
        y=1175-z*66;c.save();c.translate(560,y);ell(c,-10,16,46,24,hx("F2C48D"),INK,7);ell(c,14,-12,38,36,hx("D9822B"),INK,8);c.new_path();c.arc(14,-12,18,0,5);c.set_source_rgb(*INK);c.set_line_width(6);c.stroke();ln(c,-46,2,-58,-26,INK,6);c.restore()
        if lab: tx(c,lab,440,600,90,Y)
    def q(c,t,u,L): k=(u%2.4)/2.4;well(c,t,3*sm(k/.45) if k<.55 else 3-2*sm((k-.6)/.3),"DAY" if k<.55 else "NIGHT")
    def r(c,t,u,L): n=min(8.,u/ (L/8.6)+1);i=int(n) if n<8 else 8;fr_=min(1,(u/(L/8.6))-(i-1));well(c,t,(i-1)+3*sm(fr_/.6)-(2*sm((fr_-.65)/.35) if i<8 else 0),f"DAY {i}")
    def w(c,t,u,L): well(c,t,10,"OUT!")
    return G(("dot","4A7C2F","548A37"),[("A snail is in a well, ten metres deep.|Each day it climbs three. Each night, it slides back two.",.2,"UP 3, DOWN 2","EVERY DAY",q,""),("On which day does it get out?",3.8,"WHICH DAY IS","IT OUT?",q,"q"),("Not day ten! Watch it climb. One metre a day, until the last jump.",1.2,"NOT DAY 10!","WATCH...",r,"r"),("Day eight! Once it reaches the top, it never slides back.",.4,"DAY 8!","IT'S OUT",w,"p")],(900,1640,.4))
def gorilla():
    n=9;T_=8.6
    def sc(c,t,u,ghost=1.):
        ln(c,60,1250,1020,1250,CR,14)
        for x,per,ph,col in((300,1.15,.3,BL),(790,1.37,.8,BL)): ball_(c,x,1190-430*abs(math.sin(math.pi*(u/per+ph))),62,col)
        g=(u-2.2)/5.2
        if 0<g<1: x=1180-1280*g;c.save();c.translate(x,700+14*math.sin(u*7));k=.42*ghost;ell(c,0,170*k*2.2,150*k,190*k,hx("F6F6FF"),INK,8);head(c,0,0,k);c.restore()
        ball_(c,545,1190-560*abs(math.cos(math.pi*u*n/T_)),66,RED)
    def d(c,t,u,L): sc(c,t,min(u,T_))
    def rw(c,t,u,L): sc(c,t,2.4+ (u/L)*4.6);c.new_path();x=1180-1280*(((2.4+(u/L)*4.6)-2.2)/5.2);c.arc(x,760,190,0,7);c.set_source_rgb(*Y);c.set_line_width(14);c.stroke()
    def a(c,t,u,L): tx(c,n,540,820,420,Y,pop(u))
    return G(("grid","243B6B","2C467C"),[("How many times does the red ball bounce? Count!",T_-3.1,"COUNT THE RED","BALL'S BOUNCES",d,"q"),("Nine! But, did you see the monkey walk past?",.6,"NINE! BUT...","SEE THE MONKEY?",a,"r"),("Look again. He walked right through!",1.6,"HE WAS THERE!","WATCH AGAIN",rw,""),("When you focus on one thing, your brain hides the rest.",.4,"FOCUS HIDES","EVERYTHING ELSE",a,"h")])
def straw(c,x,y,k): c.save();c.translate(x,y);c.scale(k,k);c.move_to(0,95);c.curve_to(-110,20,-95,-70,0,-55);c.curve_to(95,-70,110,20,0,95);c.set_source_rgb(*RED);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(9);c.stroke();[ell(c,a,b,5,8,Y) for a,b in((-38,-10),(0,-20),(38,-10),(-20,24),(20,24),(0,56))];[ell(c,q*26,-62,24,12,GR,INK,6) for q in(-1,0,1)];c.restore()
def berry():
    def d(m):
        def g(c,t,u,L):
            for x,w in((290,0),(790,1)): panel(c,x-220,560,440,560,(GN if w==0 else hx("8A8A95")) if m else CR)
            bn(c,290,830,2.3,.1*math.sin(t*4));straw(c,790,820,1.7);tx(c,"BANANA",290,1060,72);tx(c,"STRAWBERRY",790,1060,58)
            if m: tx(c,"BERRY!",290,640,88,Y,pop(u,.2),-.06);tx(c,"NOPE",790,640,88,WH,pop(u,.7),.06)
        return g
    return G(("wave","C2477F","CC558B"),[("Only one of these is a real berry. Which one?",3.4,"ONLY ONE IS","A REAL BERRY",d(0),"q"),("The banana! I am not joking.",.6,"THE BANANA!","SERIOUSLY",d(1),"rp"),("A true berry grows from one ovary, in one flower. Bananas do. Strawberries do not.",.4,"SCIENCE SAYS SO","BLAME THE FLOWER",d(1),"h")],(540,1560,.52))
def pizza():
    A=[math.pi/2,math.pi/2+2*math.pi/3,math.pi/2+4*math.pi/3];R=370;dd=95
    def base(c,cuts,u=9,num=0,par=0):
        ell(c,540,880,R+34,R+34,hx("D79A4B"),INK,12);ell(c,540,880,R,R,hx("FFD36B"));[ell(c,540+a,880+b,44,44,RED,hx("A83325"),7) for a,b in((-190,-150),(170,-190),(230,60),(-240,90),(20,0),(-60,240),(140,230),(-20,-270))]
        for i in range(cuts):
            w=A[i] if not par else i*math.pi/3;o=dd if not par else 0;h=math.sqrt(R*R-o*o)+34;p=min(1,max(0,(u-i*.7)/.5));mx,my=540+o*math.cos(w),880+o*math.sin(w);dx,dy=-math.sin(w),math.cos(w)
            if p>0: ln(c,mx-dx*h,my-dy*h,mx-dx*h+dx*2*h*p,my-dy*h+dy*2*h*p,WH,16)
        if num:
            L_=[(0,0)]+[(R*.66*math.cos(w),R*.66*math.sin(w)) for w in A]+[(-R*.7*math.cos(w),-R*.7*math.sin(w)) for w in A];[tx(c,i+1,540+x,880+y,96,Y if i else GN,pop(u,2.2+i*.3)) for i,(x,y) in enumerate(L_)]
    return G(("diag","7A2F2F","873838"),[("One pizza. Three straight cuts. What is the most pieces you can get?",3.4,"3 CUTS. HOW","MANY PIECES?",lambda c,t,u,L:base(c,0),"q"),("Six? Most people stop there.",.5,"SIX?","MOST SAY 6",lambda c,t,u,L:base(c,3,u*2,0,1),""),("Do not cut through the middle. Seven!",2.6,"SEVEN!","COUNT THEM",lambda c,t,u,L:base(c,3,u,1),"r"),("Each cut should cross all the others, at a new spot.",.4,"CROSS EVERY CUT","AT A NEW SPOT",lambda c,t,u,L:base(c,3,9,1),"h")],(540,1640,.4))
def barber():
    def st(c,x,w,t):
        c.save();rr(c,x,480,w,780,40);c.clip();c.set_source_rgb(*WH);c.paint();o=(t*70)%150
        for i in range(-10,12):
            a=i*150+o;c.move_to(a,1260);c.line_to(a+75,1260);c.line_to(a+855,480);c.line_to(a+780,480);c.close_path();c.set_source_rgb(*(RED if i%2 else hx("2456C6")));c.fill()
        c.restore();rr(c,x,480,w,780,40);c.set_source_rgb(*INK);c.set_line_width(14);c.stroke()
    g=lambda a,b:(lambda c,t,u,L:(lambda w:st(c,540-w/2,w,t))(a+(b-a)*sm((u-.3)/1.2)))
    return G(("dot","3E4A59","47546A"),[("Which way are these stripes moving? Up, or down?",2.8,"UP OR","DOWN?",g(170,170),"q"),("Neither! Watch, when I open the window.",1.,"NEITHER!","LOOK WIDER",g(170,960),"r"),("They only slide sideways. A narrow window hides the real direction.",.4,"THEY SLIDE","SIDEWAYS",g(960,960),"")],(830,1600,.44))
def fold():
    S_=[(10,"10 cm","A HAND"),(20,"105 m","A TOWER"),(30,"107 km","SPACE!"),(42,"439,805 km","PAST THE MOON")];assert round(1e-4*2**10*100)==10 and round(1e-4*2**20)==105 and round(1e-7*2**30)==107 and round(1e-7*2**42)==439805
    def pap(c,t,u,L): k=min(5,int(u/.6));w=700/(1.35**k);panel(c,540-w/2,860-w*.36,w,w*.72,WH);tx(c,f"{k} FOLDS" if k else "PAPER",540,1210,90,Y)
    def q(c,t,u,L): panel(c,390,760,300,216,WH);[tx(c,s,[200,540,880][i],1130,56,Y,pop(u,i*.3)) for i,s in enumerate(("A HOUSE","A TOWER","THE MOON"))]
    def r(c,t,u,L):
        for i,(n,a,b) in enumerate(S_):
            k=pop(u,i*L/4.6)
            if k>.01: panel(c,70,480+205*i,940,180,CR if i<3 else Y);tx(c,f"{n} FOLDS",280,570+205*i,66,WH,k);tx(c,a,740,540+205*i,74 if i<3 else 66,hx("FF8A1F"),k);tx(c,b,740,615+205*i,44,WH,k)
    return G(("fade","20305C","0B1026"),[("Fold a paper in half, again and again.",.6,"FOLD IT IN HALF","AGAIN AND AGAIN",pap,""),("If you could fold it forty two times, how thick is it?",3.2,"42 FOLDS","HOW THICK?",q,"q"),("Ten folds, ten centimetres. Twenty, a tower. Thirty, you reach space.",.9,"IT GROWS","CRAZY FAST",r,"r"),("Forty two folds? You pass the moon! That is the power of doubling.",.4,"PAST THE MOON!","POWER OF 2",lambda c,t,u,L:r(c,t,99,L),"p")],(540,1620,.42))
def clock():
    def face(c,sx,h_,m_,big=1):
        c.save();c.translate(540,860);c.scale(sx if abs(sx)>.02 else .02,1);ell(c,0,0,350,350,hx("B9E3F5"),INK,22);ell(c,0,0,310,310,WH)
        for i in range(12): w=i*math.pi/6;ln(c,262*math.sin(w),-262*math.cos(w),(222 if i%3 else 200)*math.sin(w),-(222 if i%3 else 200)*math.cos(w),INK,12 if i%3 else 22)
        a=(h_%12+m_/60)*math.pi/6;b=m_*math.pi/30;ln(c,0,0,150*math.sin(a),-150*math.cos(a),INK,30);ln(c,0,0,222*math.sin(b),-222*math.cos(b),RED,18);ell(c,0,0,22,22,INK);c.restore()
    return G(("wave","2D6E8E","37799A"),[("This clock is in a mirror. It looks like four o'clock.",.2,"A CLOCK IN","A MIRROR",lambda c,t,u,L:face(c,-1,8,0),""),("So, what is the real time?",3.8,"WHAT IS THE","REAL TIME?",lambda c,t,u,L:face(c,-1,8,0),"q"),("Eight o'clock! A mirror swaps left and right.",.5,"8 O'CLOCK!","FLIP IT",lambda c,t,u,L:face(c,-math.cos(math.pi*sm((u-.1)/.9)),8,0),"rp"),("Quick trick. Twelve, take away what you see. Twelve minus four, is eight.",.4,"12 - 4 = 8","WORKS EVERY TIME",lambda c,t,u,L:face(c,1,8,0),"h")],(250,1600,.45))
def findq():
    nx,ny=8,8;o=(1,5)
    def d(c,t,u,L): [tx(c,"Q" if (i,j)==o else "O",95+127*i,520+106*j+5*math.sin(t*3+i),98,[WH,hx("FFD6E8")][(i+j)%2]) for i in range(nx) for j in range(ny)]
    def r(c,t,u,L): d(c,t,u,L);c.set_source_rgba(0,0,0,.62);c.paint();k=pop(u);ell(c,540,880,280*k,280*k,PK,INK,12);tx(c,"Q",540,880,380,WH,k)
    def s(c,t,u,L): [tx(c,"O" if (i,j)==(2,2) else "Q",220+160*i,560+160*j,120,Y if (i,j)==(2,2) and u>1.6 else WH) for i in range(5) for j in range(5)]
    return G(("grid","8C2F5E","99386A"),[("There is one letter Q, hiding in the O's!",4.8,"ONE Q","IN 63 O'S",d,"q"),("There! See the little tail?",.5,"FOUND IT!","TINY TAIL",r,"r"),("Now try the other way. One O, in the Q's. Harder, right?",.8,"NOW FIND","THE O",s,""),("Your brain spots something extra, faster than something missing.",.4,"EXTRA IS EASY","MISSING IS HARD",s,"")],(540,1610,.42))
def kani():
    V=[(540,620),(265,1112),(815,1112)]
    def d(m):
        def g(c,t,u,L):
            for i,(x,y) in enumerate(V):
                s=0 if not m else 2.2*sm((u-.2)/1.2);o=[(V[j][0]-x,V[j][1]-y) for j in range(3) if j!=i];a=sorted(math.atan2(q,p) for p,q in o);a0,a1=a
                if a1-a0>math.pi: a0,a1=a1,a0+2*math.pi
                c.new_path();c.move_to(x,y);c.arc(x,y,120,a1+s,a0+2*math.pi+s);c.close_path();c.set_source_rgb(*hx("1C1C28"));c.fill()
        return g
    def bd(f): return lambda c,t,u,L:(panel(c,60,475,960,790,hx("F3EFE6")),f(c,t,u,L))
    return G(("ray","37606B","406C78"),[("Do you see a white triangle? How many sides does it have?",3.,"SEE THE WHITE","TRIANGLE?",bd(d(0)),"q"),("There is no triangle! Watch, I turn the circles.",1.1,"NO TRIANGLE!","IT'S NOT THERE",bd(d(1)),"r"),("Your brain drew the edges by itself. It hates unfinished shapes.",.4,"YOUR BRAIN","DREW IT",bd(d(0)),"")])
def thunder():
    def bolt(c,x,y,k): c.new_path();[c.line_to(x+a*k,y+b*k) for a,b in((20,-170),(-70,20),(-5,10),(-40,170),(75,-40),(8,-30),(60,-170))];c.close_path();c.set_source_rgb(*Y);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(10);c.stroke()
    def cl_(c): [ell(c,540+a,560+b,r,r*.8,hx("6B7280")) for a,b,r in((-230,20,120),(-90,-30,150),(90,-20,160),(240,25,115))]
    def d(m):
        def g(c,t,u,L):
            if m==0 and u%4<.18: c.set_source_rgba(1,1,1,.55);c.paint()
            cl_(c);z=u%4
            if m or z<1.: bolt(c,540,820,1.05)
            if m==0 and 1<z<3.9: tx(c,min(3,int(z-1)+1),540,900,260,WH)
            if m==1: ln(c,170,1190,910,1190,WH,12);[ln(c,x,1165,x,1215,WH,10) for x in(170,910)];tx(c,"1 km",540,1120,130,Y,pop(u,.2))
            if m==2: [tx(c,s,540,1080+i*105,74,[Y,WH][i],pop(u,i*.9)) for i,s in enumerate(("LIGHT: INSTANT","SOUND: 340 m/s"))]
        return g
    return G(("fade","111827","374151"),[("Flash! One, two, three. Boom!|How far away is the storm?",2.6,"3 SECONDS LATER:","BOOM! HOW FAR?",d(0),"q"),("About one kilometre!",.7,"ABOUT 1 km!","REMEMBER THIS",d(1),"r"),("You see light at once, but sound is slow. Every three seconds, is one kilometre.",.4,"3 SECONDS","= 1 KILOMETRE",d(2),"")],(250,1610,.44))
def shake():
    n=5;P_=[(540+350*math.sin(i*2*math.pi/5),880-330*math.cos(i*2*math.pi/5)) for i in range(5)];E=[(i,j) for i in range(5) for j in range(i+1,5)];assert len(E)==10;CO=[RED,BL,GN,PK]
    def d(m):
        def g(c,t,u,L):
            k=0 if m==0 else min(10,int(u/(L-.8)*10)+1) if m==1 else 10
            for i,j in E[:k]: ln(c,*P_[i],*P_[j],CO[i],16)
            [hd(c,x,y,.33,look=math.sin(t*2+i)) for i,(x,y) in enumerate(P_)]
            if m==1: tx(c,k,540,880,170,Y)
            if m==2: tx(c,"4+3+2+1",540,880,120,Y,pop(u,.2))
        return g
    return G(("dot","B5652B","BF7138"),[("Five friends meet. Everyone shakes hands with everyone, once.",.2,"5 FRIENDS","ALL SHAKE HANDS",d(0),""),("How many handshakes?",3.8,"HOW MANY","HANDSHAKES?",d(0),"q"),("Let us count. The first shakes four, the next one three.",1.6,"COUNTING...","",d(1),"r"),("Ten! Four, plus three, plus two, plus one.",.6,"TEN!","NOT 20",d(2),"p")],(540,1640,.38))
def countf():
    T_=["THE CHIEF","OF THE FARM","IS FOND OF","A CUP OF TEA"];n=sum(s.count("F") for s in T_);assert n==6,n
    def d(m):
        def g(c,t,u,L):
            panel(c,60,480,960,740,hx("FFFDF4"));c.select_font_face("Poppins",C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD);c.set_font_size(124);q=0
            for i,s in enumerate(T_):
                w=c.text_extents(s)[4];x=540-w/2;y=640+i*165
                for z in s:
                    e=c.text_extents(z)[4]
                    if z=="F":
                        q+=1
                        if m and u>q*.35: ell(c,x+e/2,y-42,56,66,Y)
                    c.move_to(x,y);c.set_source_rgb(*(RED if m and z=="F" and u>q*.35 else INK));c.show_text(z);x+=e
        return g
    return G(("diag","2F5D8C","386899"),[("Count every letter F. One try only!",5.,"COUNT THE","LETTER F",d(0),"q"),("There are six! Did you find only three?",1.4,"SIX!","NOT 3",d(1),"r"),("The word of, sounds like ov. So your brain skips its F.",.6,"'OF' SOUNDS LIKE","'OV'",d(1),"")])
def hermann():
    def d(m):
        def g(c,t,u,L):
            c.rectangle(60,460,960,810);c.set_source_rgb(*WH);c.fill()
            for i in range(6):
                for j in range(5): c.rectangle(80+157*i,480+157*j,122,122);c.set_source_rgb(*((0,0,0) if m<2 else [q+(1-q)*.0 for q in hx("1D2A6B")]));c.fill()
            if m==1: x,y=80+157*3-17,480+157*2-17;c.new_path();c.arc(x,y,34+4*math.sin(t*8),0,7);c.set_source_rgb(*RED);c.set_line_width(9);c.stroke()
        return g
    return G(("fade","5A5A66","3A3A44"),[("Do you see grey dots, where the white lines cross?",2.6,"SEE THE","GREY DOTS?",d(0),"q"),("Now look straight at one. It disappears!",2.2,"LOOK STRAIGHT","AT ONE",d(1),"r"),("There are no dots. Scientists still argue about why we see them!",.4,"NO DOTS AT ALL","EVEN EXPERTS ARGUE",d(0),"")],(540,1590,.46))
def monty():
    def bx(c,x,y,l,o=0,hot=0,it=None):
        c.save();c.translate(x,y)
        if o and it=="b": bn(c,0,-110,1.6)
        c.rectangle(-130,-60,260,220);c.set_source_rgb(*(Y if hot else hx("C98B4A")));c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(11);c.stroke();c.save();c.translate(0,-60-(130 if o else 0));c.rectangle(-145,-44,290,46);c.set_source_rgb(*hx("E0A763"));c.fill_preserve();c.set_source_rgb(*INK);c.stroke();c.restore();tx(c,l,0,55,130);c.restore()
    def d(m):
        def g(c,t,u,L):
            for i in range(3): bx(c,200+340*i,880,"ABC"[i],(m>=1 and i==2) or (m==3 and i==1),(i==0 and m<3) or (i==1 and m==3),"b" if i==1 else None)
            if m<3: tx(c,"YOU",200,1130,80,Y)
            if m>=1: tx(c,"EMPTY",880,1130,70)
            if m==2: tx(c,"STAY OR SWITCH?",540,570,84,WH,1+.04*math.sin(t*7))
        return g
    def w(c,t,u,L):
        for i,(a,b) in enumerate((("STAY","1 in 3"),("SWITCH","2 in 3"))): y=560+300*i;panel(c,80,y,920,250,CR if i==0 else Y);tx(c,a,320,y+125,96,WH,pop(u,i*.4));tx(c,b,760,y+125,110,RED if i==0 else GN,pop(u,.2+i*.4))
    return G(("wave","245C4A","2C6955"),[("One box hides a banana. You pick A.",.3,"PICK A BOX","YOU CHOOSE A",d(0),""),("I know where it is, so I open C. Empty!",.3,"I OPEN C","IT'S EMPTY",d(1),""),("Do you keep A, or switch to B?",3.6,"KEEP A OR","SWITCH TO B?",d(2),"q"),("Always switch!",.8,"SWITCH!","ALWAYS",d(3),"r"),("Your first pick was right one time in three. So switching wins two times in three.",.5,"SWITCHING","WINS TWICE AS OFTEN",w,"h")],(830,1610,.42))
def die(c,x,y,n,r=0,k=1,f=WH):
    c.save();c.translate(x,y);c.rotate(r);c.scale(k,k);rr(c,-115,-115,230,230,44);c.set_source_rgb(*f);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(12);c.stroke()
    q={1:[(0,0)],2:[(-1,-1),(1,1)],3:[(-1,-1),(0,0),(1,1)],4:[(-1,-1),(1,1),(1,-1),(-1,1)],5:[(-1,-1),(1,1),(1,-1),(-1,1),(0,0)],6:[(-1,-1),(1,1),(1,-1),(-1,1),(-1,0),(1,0)]}[n];[ell(c,a*58,b*58,20,20,INK if f==WH else WH) for a,b in q];c.restore()
def dice():
    A=[4,2,5];assert 21-sum(A)==10
    def d(m):
        def g(c,t,u,L):
            for i,n in enumerate(A):
                x=200+340*i;s=u*9 if m==0 and u<.9 else 0;die(c,x,700,n if not s else 1+int(u*14+i)%6,s)
                if m==2: die(c,x,1060,7-n,0,pop(u,.3+i*.5),RED);tx(c,"+",x,880,80,Y,pop(u,.3+i*.5))
                elif m==1: tx(c,"?",x,1050,170,Y)
        return g
    return G(("diag","4C2A6E","563379"),[("Three dice. You see four, two, and five.",.3,"3 DICE","4 + 2 + 5",d(0),""),("What is the total, hidden underneath?",3.8,"WHAT'S THE TOTAL","UNDERNEATH?",d(1),"q"),("Ten! Three, plus five, plus two.",1.,"TEN!","3 + 5 + 2",d(2),"rp"),("On a dice, opposite sides always add up to seven. Check one at home!",.4,"OPPOSITE SIDES","ADD UP TO 7",d(2),"h")],(540,1580,.48))
def octo():
    def o(c,t,m,u=0):
        f=hx("F0668A")
        for i in range(8): x=540+(i-3.5)*88;c.move_to(540+(i-3.5)*46,930);c.curve_to(x,1060,x+40*math.sin(t*3+i),1130,x+50*math.sin(t*3+i+1),1230);c.set_source_rgb(*INK);c.set_line_width(66);c.set_line_cap(C.LINE_CAP_ROUND);c.stroke_preserve();c.set_source_rgb(*f);c.set_line_width(46);c.stroke()
        ell(c,540,740,240,250,f,INK,13);c.rectangle(360,880,360,60);c.set_source_rgb(*f);c.fill()
        for s in(-1,1): ell(c,540+s*88,690,54,62,WH,INK,9);ell(c,540+s*88+14*math.sin(t*2),698,26,28,INK)
        c.move_to(490,772);c.curve_to(515,800,565,800,590,772);c.set_source_rgb(*INK);c.set_line_width(13);c.stroke()
        if m: [item(c,"h",x,y,(1.05+.12*math.sin(t*9+i))*pop(u,.2+i*.4)) for i,(x,y) in enumerate(((410,880),(540,900),(670,880)))]
    return G(("fade","0B4F6C","052B45"),[("How many hearts does an octopus have? One, three, or five?",3.4,"HOW MANY HEARTS?","1, 3 OR 5",lambda c,t,u,L:o(c,t,0),"q"),("Three hearts! Such a romantic.",.7,"THREE HEARTS!","SO ROMANTIC",lambda c,t,u,L:o(c,t,1,u),"rp"),("Two push blood through the gills. One feeds the rest of the body.",.4,"2 FOR THE GILLS","1 FOR THE BODY",lambda c,t,u,L:o(c,t,1,9),"h")],(250,1620,.42))
def after():
    def d(m):
        def g(c,t,u,L):
            c.rectangle(0,430,1080,980);c.set_source_rgb(.97,.97,.97);c.fill()
            if m==0: c.save();c.translate(540,812);c.scale(1.35,1.35);c.move_to(-330,-60);c.curve_to(-250,190,250,190,330,-90);c.curve_to(210,40,-190,40,-330,-60);c.close_path();c.set_source_rgb(*hx("1C2BE0"));c.fill();c.restore()
            ell(c,540,900,13,13,WH if m==0 else INK,INK,5)
            if m==0 and u>2.: tx(c,max(1,int(L-u)+1),940,520,110,RED)
        return g
    return G(("grid","3B3B47","454552"),[("Stare at the dot, on my blue banana. Do not blink.",9.4,"STARE AT","THE DOT",d(0),""),("Now! Keep looking at the dot. What colour is it?",3.,"KEEP LOOKING!","WHAT COLOUR?",d(1),"r"),("Yellow! The blue cells in your eyes got tired, so you see the opposite.",.5,"TIRED EYES SEE","THE OPPOSITE",d(1),"h")],(540,1660,.36))
def lily():
    n=30;P_=[(R_.uniform(130,950),R_.uniform(520,1230)) for _ in range(128)]
    def pond(c,k,day,t):
        rr(c,60,460,960,820,60);c.set_source_rgb(*hx("2B86C5"));c.fill_preserve();c.save();c.clip();w=960*min(1,k)
        i=0
        for gx in range(12):
            for gy in range(10):
                if (gx*10+gy)/120.<k: x,y=105+80*gx,505+82*gy;c.new_path();c.move_to(x,y);c.arc(x,y,42,.35+gx,6.0+gx);c.close_path();c.set_source_rgb(*[hx("3FA34D"),hx("4DB85C")][(gx+gy)%2]);c.fill()
        c.restore();rr(c,60,460,960,820,60);c.set_source_rgb(*INK);c.set_line_width(12);c.stroke()
        if day: tx(c,f"DAY {day}",540,870,170,Y)
    return G(("dot","1E5F4F","276B5A"),[("A plant doubles in size, every day. It fills the lake on day thirty.",.2,"IT DOUBLES","EVERY DAY",lambda c,t,u,L:pond(c,2**(min(0,(u/L*7)-6.5)),0,t),""),("On which day was the lake half full?",3.6,"WHEN WAS IT","HALF FULL?",lambda c,t,u,L:pond(c,.5,0,t),"q"),("Not fifteen. Day twenty nine! Just one day before.",.7,"DAY 29!","NOT 15",lambda c,t,u,L:pond(c,.5,29,t),"r"),("One more doubling, and it is full. Doubling looks slow, until it is not.",.4,"ONE DAY LATER","FULL!",lambda c,t,u,L:pond(c,.5 if u<.8 else 1,30 if u>.8 else 29,t),"h")])
def chunk():
    N="196920271234"
    def raw(c,t,u,L): panel(c,60,700,960,300,hx("17171F"));[tx(c,z,112+78*i,850,92,WH) for i,z in enumerate(N)]
    def ch(m):
        def g(c,t,u,L):
            for i,(a,b,col) in enumerate((("1969","MOON LANDING",RED),("2027","THIS YEAR",BL),("1234","EASY!",GN))): y=500+255*i;k=pop(u,i*L/3.6) if m==0 else 1;panel(c,90,y,900,220,col);tx(c,a if m<2 else "????",540,y+80,130,WH,k);tx(c,b,540,y+172,52,Y,k)
        return g
    return G(("ray","514A9D","5B54A8"),[("Can you remember this number? Twelve digits!",2.4,"REMEMBER THIS","12 DIGITS",raw,"q"),("Too hard? Use a trick. Cut it into three pieces.",.3,"TOO HARD?","CUT IT IN 3",ch(0),"r"),("The moon landing. This year. And, one two three four.",.7,"NOW IT'S","A STORY",ch(1),""),("Say it now! Your brain keeps three pieces, better than twelve.",1.2,"SAY IT","OUT LOUD!",ch(2),"h")],(540,1590,.46))
def nines():
    def hand(c,fd,t,num=1):
        for i in range(10):
            x=108+96*i+(18 if i>4 else -18);dn=(i+1)==fd;h=[150,250,290,260,190][i if i<5 else 9-i] if 0 else [190,260,290,250,170,170,250,290,260,190][i];h=60 if dn else h;rr(c,x-38,1040-h,76,h+60,36);c.set_source_rgb(*(hx("E8A66F") if not dn else hx("B87B4A")));c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(9);c.stroke();tx(c,i+1,x,1150,46,Y if dn else WH)
    def d(n,ans=0):
        def g(c,t,u,L):
            hand(c,n,t);tx(c,f"9 × {n} = "+(str(9*n) if ans else "?"),540,570,130,Y)
            if ans: tx(c,n-1,(108+96*(n-1)-18)/2+20,1260,120,GN,pop(u,.5));tx(c,10-n,(108+96*(n-1)+1000)/2+30,1260,120,PK,pop(u,1.1))
        return g
    assert all(9*n==10*(n-1)+(10-n) for n in range(1,11))
    return G(("wave","2C5F9E","366AAA"),[("Your hands know the nine times table! Hold up ten fingers.",.2,"YOUR HANDS CAN","MULTIPLY BY 9",lambda c,t,u,L:hand(c,0,t),""),("Nine times four. Fold finger number four.",.3,"9 × 4: FOLD","FINGER 4",d(4),""),("Three on the left, six on the right. Thirty six!",.7,"3 AND 6","= 36!",d(4,1),"r"),("Your turn. Nine times seven!",3.6,"YOUR TURN!","9 × 7",d(7),"q"),("Six, and three. Sixty three! It works for all of them.",.5,"63!","IT ALWAYS WORKS",d(7,1),"p")],(540,1640,.38))
def poggen():
    sl=.66;Y0=640;ye=lambda x:Y0+(x-120)*sl
    def d(m):
        def g(c,t,u,L):
            panel(c,60,470,960,810,CR);ln(c,120,Y0,400,ye(400),INK,14)
            for q,col,o in(("A",BL,-85),("B",RED,0)): ln(c,680,ye(680)+o,860,ye(860)+o,col,14);tx(c,q,920,ye(860)+o+(10 if o else 30),84,col)
            a=1 if m==0 else max(.25,1-sm(u/.8)*.75);c.rectangle(400,480,280,790);c.set_source_rgba(*hx("5D7B4C"),a);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(10);c.stroke()
            if m: p=sm((u-.6)/.8);ln(c,400,ye(400),400+280*p,ye(400+280*p),RED,14) if p>.02 else None
        return g
    return G(("grid","7B5A2A","876534"),[("A line goes behind the wall. Which one comes out? A, or B?",3.,"WHICH LINE","CONTINUES?",d(0),"q"),("It is B! Look through the wall.",1.3,"IT'S B!","LOOK THROUGH",d(1),"r"),("When part of a slanted line is hidden, your brain guesses the angle a bit wrong.",.4,"YOUR BRAIN GUESSES","THE ANGLE WRONG",d(1),"")],(830,1610,.44))
def moonfall():
    def fe(c,x,y,r): c.save();c.translate(x,y);c.rotate(r);ell(c,0,0,28,95,WH,INK,8);ln(c,0,-80,0,130,INK,6);c.restore()
    def d(m):
        def g(c,t,u,L):
            [ell(c,(i*137)%1080,440+(i*89)%620,4,4,WH) for i in range(30)];ell(c,540,1900,1100,700,hx("C9CDD6"),INK,12);[ell(c,x,y,w,w*.35,hx("AEB3BF")) for x,y,w in((180,1360,70),(880,1340,90),(560,1300,50))]
            p=0 if m==0 else min(1,(max(0,u-.3)/1.7)**2) if m==1 else 1;y=720+480*p;bn(c,340,y,1.7,.2);fe(c,740,y-10,.25 if p<1 else 1.3);tx(c,"BANANA",340,y-150,56,Y) if p<.9 else 0;tx(c,"FEATHER",740,y-170,56,Y) if p<.9 else 0
        return g
    return G(("fade","05060F","232842"),[("I am on the moon! I drop a banana, and a feather. Which lands first?",3.,"ON THE MOON:","WHICH LANDS FIRST?",d(0),"q"),("They land together!",1.6,"TOGETHER!","AT THE SAME TIME",d(1),"r"),("There is no air on the moon, to slow the feather. An astronaut tested it, in 1971.",.4,"NO AIR","TO SLOW IT DOWN",d(2),"h")],(540,1640,.4))
def price():
    assert abs(1.05+.05-1.10)<1e-9 and abs(1.05-.05-1)<1e-9
    def bx(c,x,y): c.rectangle(x-90,y-60,180,150);c.set_source_rgb(*hx("C98B4A"));c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(10);c.stroke();c.rectangle(x-100,y-95,200,44);c.set_source_rgb(*hx("E0A763"));c.fill_preserve();c.set_source_rgb(*INK);c.stroke()
    def d(m):
        def g(c,t,u,L):
            panel(c,60,480,960,340,CR);bx(c,240,650);tx(c,"+",400,650,110);bn(c,535,650,1.);tx(c,"= 1.10",835,650,104,Y)
            if m==1: panel(c,60,860,960,340,Y);tx(c,"BOX = BANANA + 1.00",540,1030,78,WH,pop(u,.2))
            if m>=2: a,b,col=(("1.00","0.10",RED),("1.05","0.05",GN))[m-2];panel(c,60,860,960,340,CR);bx(c,220,1035);tx(c,a,430,1035,92,WH);bn(c,660,1030,.85);tx(c,b,880,1035,92,col,pop(u,.3))
        return g
    return G(("diag","8A3B12","97461B"),[("A box and a banana cost one ringgit ten.",.2,"TOGETHER:","RM 1.10",d(0),""),("The box costs one ringgit more than the banana. How much is the banana?",3.8,"HOW MUCH IS","THE BANANA?",d(1),"q"),("Ten sen? No! Then the box is only ninety sen more.",.4,"10 SEN?","NOPE!",d(2),""),("It is five sen! One ringgit five, plus five sen.",.7,"5 SEN!","CHECK IT",d(3),"rp"),("Your fast brain answers first. Your slow brain checks. Always check!",.4,"FAST BRAIN GUESSES","SLOW BRAIN CHECKS",d(3),"h")],(540,1580,.48))
NAMES=[y2027,hering,snail,sleeper,venus,eleven,ponzo,months,gorilla,berry,pizza,barber,fold,clock,findq,octo,kani,price,shake,countf,hermann,monty,dice,after,lily,chunk,poggen,moonfall,nines,thunder]
assert len(NAMES)==30
K.ALL.clear();K.ALL.update({f"fri_{i+1:02d}_{g.__name__}":g for i,g in enumerate(NAMES)})
if __name__=="__main__":
    if sys.argv[1]=="sheet":
        R=[]
        for n in (sys.argv[3:] or ALL):
            try:
                D,f,v,tk,win,ev=ALL[n]();e=v.env(D);R.append(np.hstack([cv2.resize(fr(f,t,e[int(t*30)]),(216,384),interpolation=cv2.INTER_AREA) for t in(.3,D*.3,win-.8,win+1.6,D-.4)]));print(n,"len",round(D,1),"win",round(win,1))
            except Exception as x: print("FAIL",n,repr(x))
        if len(R)%2: R.append(R[0]*0)
        cv2.imwrite(sys.argv[2],cv2.cvtColor(np.vstack([np.hstack(R[i:i+2]) for i in range(0,len(R),2)]),cv2.COLOR_RGB2BGR))
    else: make(sys.argv[1],sys.argv[2])
