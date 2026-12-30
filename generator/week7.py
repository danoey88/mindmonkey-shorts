"thirty ideas for Sun 3 Jan 2027"
from lib6 import *
def sq14():
    assert sum(k*k for k in(1,2,3))==14
    X,Yy,S=240,520,200;L_=[(i,j,k) for k in(1,2,3) for i in range(4-k) for j in range(4-k)]
    def b(c): [c.rectangle(X+i*S,Yy+j*S,S,S) for i in range(3) for j in range(3)];c.set_source_rgb(*INK);c.set_line_width(16);c.stroke()
    def d(c,t,u,L): panel(c,X-30,Yy-30,3*S+60,3*S+60,CR);b(c)
    def r(c,t,u,L):
        panel(c,X-30,Yy-30,3*S+60,3*S+60,CR);i=min(13,int(u/max(.1,L-.9)*14));a,g,k=L_[i];c.rectangle(X+a*S,Yy+g*S,k*S,k*S);c.set_source_rgb(*[Y,hx("8CC8FF"),hx("FF9AC0")][k-1]);c.fill();b(c);tx(c,i+1,540,1260,130,Y)
    return G(("diag","4A5A2A","546533"),[("How many squares are in this picture? Not nine!",4.4,"HOW MANY","SQUARES?",d,"q"),("Count with me. Small ones, medium ones, and the big one.",2.4,"COUNT THEM","WITH ME",r,"r"),("Fourteen! Nine, plus four, plus one. They are square numbers too!",.4,"14!","9 + 4 + 1",TT(("9 SMALL",620,120,Y),("4 MEDIUM",800,120,hx("8CC8FF")),("1 BIG",980,120,hx("FF9AC0")),gap=.5),"p")],(540,1640,.4))
def plates():
    def f(c,x,R): ell(c,x,860,R,R,WH,INK,12);ring(c,x,860,R*.82,hx("D8DCE4"),8);ell(c,x,860,120,120,hx("B5622A"),INK,10);[ell(c,x+a,860+b,14,9,hx("F2C98A")) for a,b in((-40,-30),(30,-50),(50,20),(-20,40),(0,0))]
    def d(m): return lambda c,t,u,L:(f(c,290,232 if m==0 else 232-90*sm(u/1.)*(m==1) if m==1 else 232),f(c,790,142))
    return G(("wave","A0522D","AC5E38"),[("Two plates of food. Which one gives you more?",3.2,"WHICH PLATE","HAS MORE FOOD?",d(0),"q"),("Same food! Watch, I shrink the big plate.",1.2,"SAME FOOD!","WATCH",d(1),"r"),("On a big plate, food looks smaller. So people often serve themselves more.",.4,"BIG PLATE","LOOKS EMPTY",d(2),"")],(540,1580,.48))
def anagram():
    A,B="LISTEN","SILENT";assert sorted(A)==sorted(B);mp=[];us=set()
    for i,z in enumerate(A): j=[q for q in range(6) if B[q]==z and q not in us][0];us.add(j);mp.append(j)
    X=lambda i:120+168*i
    def tl(c,x,y,z,f): panel(c,x-72,y-90,144,180,f);tx(c,z,x,y,120,WH)
    def d(m): return lambda c,t,u,L:[(lambda p:tl(c,X(i)+(X(mp[i])-X(i))*p,850-190*math.sin(math.pi*p)*(1 if i%2 else -1),z,Y if m else CR))((sm((u-.3-i*.1)/.8) if m==1 else float(m>1))) for i,z in enumerate(A)]
    def e(c,t,u,L): [tx(c,s,540,560+i*170,100,[WH,Y][i%2],pop(u,i*.4)) for i,s in enumerate(("EARTH","= HEART","NIGHT","= THING"))]
    assert sorted("EARTH")==sorted("HEART") and sorted("NIGHT")==sorted("THING")
    return G(("fade","503A7A","30204F"),[("Mix these letters to make a new word. Hint: be quiet!",4.6,"MAKE A NEW WORD","FROM: LISTEN",d(0),"q"),("Silent! To listen, you must be silent.",1.,"SILENT!","SAME LETTERS",d(1),"rp"),("Words like this are called anagrams. Try earth, and night!",1.,"ANAGRAMS","TRY THESE",e,"h")])
def seesaw():
    assert 40*1==20*2
    def d(m):
        def g(c,t,u,L):
            a=0;x=[-180,360];ks=(.42,.28)
            a={0:0,1:-.0}.get(m,0)
            if m==0: x=[-360,360];a=-.2
            if m==1: p=sm(u/1.4);x=[-360+180*p,360];a=-.2*(1-p)
            c.save();c.translate(540,980);poly(c,[(0,0),(-90,190),(90,190)],GY,13);c.rotate(a);rr(c,-440,-22,880,44,20);c.set_source_rgb(*hx("B9763B"));c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(12);c.stroke();hd(c,x[0],-130,ks[0]);hd(c,x[1],-92,ks[1]);tx(c,"40 kg",x[0],-290,64,Y);tx(c,"20 kg",x[1],-215,64,Y);c.restore()
            if m==2: tx(c,"40 × 1 = 20 × 2",540,1290,92,WH)
        return g
    return G(("dot","3B7A57","458662"),[("Big monkey, small monkey. How can they balance?",3.4,"HOW DO THEY","BALANCE?",d(0),"q"),("The big one moves closer to the middle.",1.3,"MOVE CLOSER!","HALF WAY",d(1),"r"),("Twice as heavy, half as far. That is how a crane, and a door handle work.",.4,"TWICE AS HEAVY","HALF AS FAR",d(2),"h")],(540,1690,.34))
def knuckle():
    M=[("JAN",31),("FEB",28),("MAR",31),("APR",30),("MAY",31),("JUN",30),("JUL",31),("AUG",31),("SEP",30),("OCT",31),("NOV",30),("DEC",31)];P_=list(range(7))+list(range(5));assert all((M[i][1]==31)==(P_[i]%2==0) for i in range(12))
    def d(m):
        def g(c,t,u,L):
            c.new_path();c.move_to(120,1180);c.line_to(120,900)
            for q in range(4): x=120+210*q;c.curve_to(x+10,730,x+200,730,x+210,900) if 1 else 0
            c.line_to(960,1180);c.close_path();c.set_source_rgb(*SKN);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(13);c.stroke()
            if m:
                i=min(11,int(u/L*12.4));p=P_[i];x=225+105*p;y=770 if p%2==0 else 900;ell(c,x,y-20,30,30,RED,INK,9);tx(c,M[i][0],540,540,150,Y);tx(c,"31" if p%2==0 else "SHORT",540,1060,130,GN if p%2==0 else WH)
        return g
    return G(("ray","4B5F8A","54699A"),[("Thirty, or thirty one days? Your fist knows the answer!",.6,"30 OR 31?","ASK YOUR FIST",d(0),""),("Start on a knuckle, with January. Knuckles are long months. The gaps are short.|At the end, start again.",2.6,"KNUCKLE = 31","GAP = SHORT",d(1),"r"),("Your turn. Is August long, or short?",3.4,"AUGUST:","LONG OR SHORT?",d(0),"q"),("Long! July and August are both on a knuckle.",.6,"LONG!","31 DAYS",d(0),"p")],(540,1620,.4))
def waterfall():
    def sp(c,a,k=1):
        c.save();c.rectangle(0,440,1080,900);c.clip();c.set_source_rgb(1,1,1);c.paint();c.translate(540,890);c.rotate(a)
        for q in range(4):
            c.new_path();n=70
            for s in(0,1):
                for i in (range(n) if s==0 else range(n-1,-1,-1)): r=i*10.5;w=2.1*math.log(1+r/40.)+q*math.pi/2+s*math.pi/4;c.line_to(r*math.cos(w),r*math.sin(w))
            c.close_path();c.set_source_rgb(0,0,0);c.fill()
        c.restore();ell(c,540,890,16,16,RED,WH,5)
    def s(c,t,u,L): sp(c,-t*2.6);tx(c,max(1,int(L-u)+1),950,530,120,RED)
    def pic(c,t,u,L): c.rectangle(0,440,1080,900);c.set_source_rgb(*hx("CFE8F7"));c.fill();hd(c,540,900,1.25);ell(c,540,890,12,12,RED,WH,4)
    return G(("fade","2F2F3C","1D1D27"),[("Stare at the red dot. Do not look away. Keep going!",10.,"STARE AT THE","RED DOT",s,""),("Now look at my face. Is it moving?",3.2,"IS MY FACE","MOVING?",pic,"r"),("It is a still picture! Your motion cells got tired, so still things seem to move the other way.",.4,"IT IS STILL!","TIRED CELLS",pic,"h")],(540,1700,.32))
def bulb():
    def bu(c,x,y,on,k=1): c.save();c.translate(x,y);c.scale(k,k);[ln(c,190*math.cos(i*.785),190*math.sin(i*.785)-20,240*math.cos(i*.785),240*math.sin(i*.785)-20,Y,16) for i in range(4,9)] if on else 0;ell(c,0,-20,130,140,Y if on else hx("D5DCE6"),INK,13);c.rectangle(-55,105,110,80);c.set_source_rgb(*GY);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(11);c.stroke();c.restore()
    def sw(c,x,on,l): rr(c,x-85,1010,170,230,24);c.set_source_rgb(*CR);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(11);c.stroke();rr(c,x-34,1050 if on else 1120,68,80,14);c.set_source_rgb(*(GN if on else RED));c.fill_preserve();c.set_source_rgb(*INK);c.stroke();tx(c,l,x,1300,80)
    def d(S,b,lab): return lambda c,t,u,L:([sw(c,220+320*i,S[i],"123"[i]) for i in range(3)],bu(c,540,700,b,.95),tx(c,lab,860,560,60,Y) if lab else 0)
    return G(("wave","33476B","3C5178"),[("Three switches here. One lamp in the next room. You may go in only once.",.2,"3 SWITCHES","1 LAMP",d((0,0,0),0,""),""),("How do you find the right switch?",3.6,"WHICH SWITCH","IS IT?",d((0,0,0),0,""),"q"),("Turn on number one. Wait five minutes. Turn it off, and turn on number two.|Now go in!",.4,"1 ON, WAIT, OFF","THEN 2 ON",d((0,1,0),0,""),"r"),("Light on? Two. Off but warm? One. Off and cold? Three!",1.,"FEEL THE LAMP","WARM MEANS 1",O(["ON = 2","OFF + WARM = 1","OFF + COLD = 3"]),"p"),("Heat is a clue too, not only light.",.4,"HEAT IS","A CLUE TOO",d((0,0,0),1,""),"h")],(540,1680,.34))
def div3():
    assert 5172%3==0 and 8241%3==0
    return G(("grid","1E4D4A","255A56"),[("Can you divide this by three? Tell me in two seconds!",.3,"DIVIDE BY 3?","5172",TT(("5172",850,280,Y)),""),("Add the digits. Five, one, seven, two. Fifteen.|Fifteen divides by three. So yes!",.8,"ADD THE","DIGITS",TT(("5172",580,170,Y),("5+1+7+2 = 15",800,110,WH),("15 ÷ 3 = 5",950,110,WH),("YES!",1130,170,GN),gap=.9),""),("Your turn. Eight thousand, two hundred and forty one?",4.,"YOUR TURN!","8241 ÷ 3?",TT(("8241",850,280,Y)),"q"),("Yes! Eight, two, four, one. Fifteen again!",.8,"YES!","2747",TT(("8+2+4+1 = 15",820,120,WH),("YES!",1020,200,GN),gap=.4),"rp"),("Ten is nine plus one. So every digit leaves only itself behind.",.4,"WHY? 10 = 9 + 1","9 IS EASY",TT(("10 = 9 + 1",800,140,WH),("100 = 99 + 1",980,140,WH)),"h")],(250,1610,.43))
def venusday():
    def d(m): return lambda c,t,u,L:(sun(c,540,860,120,t),ring(c,540,860,340,GY,6),ball_(c,540+340*math.cos(t*.8),860+340*math.sin(t*.8),66,hx("F0B45A")),(tx(c,"DAY: 243",540,1270,84,Y,pop(u,.2)),tx(c,"YEAR: 225",540,1370,84,WH,pop(u,.7))) if m else 0)
    return G(("fade","120B2E","37225E"),[("On which planet is one day longer than one year?",4.,"A DAY LONGER","THAN A YEAR?",d(0),"q"),("Venus! It spins once in two hundred and forty three days.",.6,"VENUS!","IN EARTH DAYS",d(1),"r"),("But it goes around the sun in two hundred and twenty five. Happy birthday, every day!",.4,"SLOW SPIN","FAST TRIP",d(1),"h")],(540,1690,.34))
def twins():
    def pat(c,x,y,s,k=1):
        r=random.Random(s);cs=[RED,BL,Y,GN,PK,OG];a=r.sample(cs,3);t=r.randrange(4);c.save();c.translate(x,y);c.scale(k,k);rr(c,-125,-100,250,200,26);c.set_source_rgb(*a[0]);c.fill_preserve();c.save();c.clip();c.set_source_rgb(*a[1])
        if t==0: [(c.rectangle(-125+i*84,-100,42,200),c.fill()) for i in range(3)]
        if t==1: [(c.rectangle(-125,-100+i*68,250,34),c.fill()) for i in range(3)]
        if t==2: ell(c,0,0,70,70,a[1])
        if t==3: poly(c,[(-125,-100),(125,-100),(-125,100)],a[1],0)
        c.restore();star(c,r.choice((-60,0,60)),r.choice((-30,30)),34,a[2],6);rr(c,-125,-100,250,200,26);c.set_source_rgb(*INK);c.set_line_width(11);c.stroke();c.restore()
    def key(s): r=random.Random(s);a=tuple(r.sample(range(6),3));t=r.randrange(4);return a+(t,r.choice((-60,0,60)),r.choice((-30,30)))
    S_=[];s=11
    while len(S_)<11:
        if key(s) not in [key(z) for z in S_]: S_.append(s)
        s+=1
    F=S_[:];F.insert(9,S_[1]);assert len(F)==12 and F[1]==F[9] and len({key(z) for z in F})==11
    def d(m): return lambda c,t,u,L:[(pat(c,205+335*(i%3),560+235*(i//3),z,1.03+.05*math.sin(t*9)*(m and i in(1,9))),(rr(c,75+335*(i%3),455+235*(i//3),262,212,26),c.set_source_rgba(0,0,0,.65),c.fill()) if m and i not in(1,9) else 0) for i,z in enumerate(F)]
    return G(("dot","50505E","5B5B6A"),[("Twelve flags. Only two are exactly the same!",5.6,"FIND THE","TWIN FLAGS",d(0),"q"),("Here they are! Number two, and number ten.",1.,"THE TWINS!","2 AND 10",d(1),"r"),("Tip: check one thing at a time. First colour, then shape, then the star.",.4,"ONE THING","AT A TIME",d(1),"h")],(540,1660,.38))
def polar():
    def pg(c,x,y,k): c.save();c.translate(x,y);c.scale(k,k);ell(c,0,0,130,190,DK,INK,12);ell(c,0,40,85,135,WH);[ell(c,s*40,-105,26,28,WH) for s in(-1,1)];[ell(c,s*38,-102,11,13,INK) for s in(-1,1)];poly(c,[(-26,-70),(26,-70),(0,-30)],OG,7);[ell(c,s*50,190,48,20,OG,INK,8) for s in(-1,1)];c.restore()
    def pb(c,x,y,k): c.save();c.translate(x,y);c.scale(k,k);[ell(c,s*130,-120,50,50,WH,INK,12) for s in(-1,1)];ell(c,0,0,190,170,WH,INK,13);[ell(c,s*65,-25,16,19,INK) for s in(-1,1)];ell(c,0,50,70,52,hx("E8EDF2"),INK,8);ell(c,0,28,26,18,INK);c.restore()
    return G(("diag","4C89A8","5695B5"),[("Polar bears eat almost any meat. So why do they never eat penguins?",4.,"WHY DON'T THEY","EAT PENGUINS?",lambda c,t,u,L:(pb(c,300,850,1.1),pg(c,790,860,1.)),"q"),("They never meet! They live at opposite ends of the Earth.",.8,"THEY NEVER","MEET!",lambda c,t,u,L:(earth(c,540,880,260),pb(c,540,560,.55),pg(c,540,1200,.5)),"r"),("Polar bears live in the north. Wild penguins live in the south.",.4,"NORTH: BEARS","SOUTH: PENGUINS",lambda c,t,u,L:(earth(c,540,880,260),pb(c,540,560,.55),pg(c,540,1200,.5)),"h")],(540,1670,.36))
def binary():
    assert 2**10-1==1023
    def h(c,bits,lab=1):
        for i in range(5):
            up=bits>>(4-i)&1;x=230+155*i;hh=[330,390,420,390,260][i] if up else 90;rr(c,x-56,1100-hh,112,hh+40,50);c.set_source_rgb(*(Y if up else SKN));c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(12);c.stroke();tx(c,2**(4-i),x,1200,72,WH) if lab else 0
        rr(c,150,1090,780,60,28);c.set_source_rgb(*SKN);c.fill_preserve();c.set_source_rgb(*INK);c.stroke()
    def cn(c,t,u,L): n=min(31,int(u/max(.1,L-.8)*32));h(c,n);tx(c,n,540,560,170,Y)
    return G(("wave","6B4423","784E2B"),[("How high can you count, with ten fingers?",3.4,"10 FINGERS:","COUNT TO WHAT?",lambda c,t,u,L:h(c,0,0),"q"),("One thousand and twenty three!",.6,"1,023!","NOT 10",TT(("1,023",860,280,Y)),"rp"),("Give each finger a value. One, two, four, eight, sixteen. Then add.",2.6,"DOUBLE EACH","FINGER",cn,""),("One hand makes thirty one. Two hands, one thousand and twenty three. Computers count like this!",.4,"THIS IS","BINARY",lambda c,t,u,L:h(c,31),"h")],(540,1650,.38))
def vase():
    P_=[(0,150),(60,150),(110,120),(150,95),(200,110),(250,60),(300,40),(330,75),(352,62),(378,72),(400,60),(440,95),(500,85),(560,140),(640,200),(700,200)]
    def d(m):
        def g(c,t,u,L):
            a=WH;b=DK;x0,y0,w,h=140,470,800,800;c.rectangle(x0,y0,w,h);c.set_source_rgb(*b);c.fill();c.new_path();Q_=[(540-P_[0][1]-60,y0)]+[(540-q-60*0-20,y0+50+p) for p,q in P_]+[(540-240,y0+h)];Q2=[(1080-x,y) for x,y in Q_][::-1]
            [c.line_to(*p) for p in Q_+Q2];c.close_path();c.set_source_rgb(*(Y if m==1 else a));c.fill()
            if m==2: tx(c,"FACE",240,870,64,Y);tx(c,"FACE",840,870,64,Y)
            c.rectangle(x0,y0,w,h);c.set_source_rgb(*INK);c.set_line_width(12);c.stroke()
        return g
    return G(("ray","5E5E7A","686885"),[("What do you see first? A vase, or two faces?",3.2,"A VASE OR","TWO FACES?",d(0),"q"),("Here is the vase.",1.,"THE VASE","IN THE MIDDLE",d(1),"r"),("And here are two faces, looking at each other!",.8,"TWO FACES","NOSE TO NOSE",d(2),""),("Your brain can pick only one at a time. Try to see both. You cannot!",.4,"ONE AT A TIME","TRY BOTH?",d(0),"h")],(540,1610,.42))
def heart():
    assert 70*60*24==100800
    d=lambda m:lambda c,t,u,L:(item(c,"h",540,800,4.4*(1+.1*max(0,math.sin(t*7.4)))),tx(c,"100,000",540,1190,170,Y,pop(u,.1)) if m else 0,tx(c,"70 A MINUTE",540,1190,90) if not m else 0)
    return G(("fade","6B1F38","3B0F1F"),[("Your heart is working right now. How many times does it beat in one day?",3.6,"HEARTBEATS","IN ONE DAY?",d(0),"q"),("About one hundred thousand!",1.,"ABOUT 100,000","EVERY DAY",d(1),"rp"),("Seventy a minute, for one thousand four hundred and forty minutes. It never takes a holiday!",.4,"70 × 1,440","NO HOLIDAYS",d(1),"h")],(540,1620,.42))
def magic():
    Q_=[2,7,6,9,5,1,4,3,8];assert all(sum(Q_[i] for i in l)==15 for l in((0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)));W_=[(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]
    def d(m):
        def g(c,t,u,L):
            hl=W_[int(u*2.2)%8] if m==1 else ()
            for i,n in enumerate(Q_):
                x,y=300+240*(i%3),600+240*(i//3);panel(c,x-108,y-108,216,216,Y if i in hl else CR);hid=m==0 and i in(1,3,8);tx(c,"?" if hid else n,x,y,130,RED if hid else WH)
            if m==1: tx(c,"= 15",540,1290,110,Y)
        return g
    return G(("diag","4D356B","573E77"),[("Every row, column and diagonal adds to fifteen. Fill the gaps!",5.,"ALWAYS 15","FILL THE GAPS",d(0),"q"),("Seven, nine, and eight! Check every line.",3.,"7, 9 AND 8!","EVERY LINE",d(1),"rp"),("It is called a magic square. People in China knew it more than two thousand years ago.",.4,"A MAGIC SQUARE","2,000+ YEARS OLD",d(1),"h")],(540,1660,.36))
def spacesound():
    def d(m):
        def g(c,t,u,L):
            [ell(c,(i*173)%1080,450+(i*97)%820,4,4,WH) for i in range(40)];hd(c,540,880,.62);c.new_path();c.arc(540,870,225,0,7);c.set_source_rgba(.8,.93,1,.25);c.fill_preserve();c.set_source_rgb(*WH);c.set_line_width(14);c.stroke()
            if m==0: [ (c.new_path(),c.arc(540,870,260+((t*220+i*90)%270),-.5,.5),c.set_source_rgba(1,.9,.3,.8),c.set_line_width(12),c.stroke()) for i in range(3)]
            if m: tx(c,"...",860,870,170,GY)
        return g
    return G(("fade","04050E","1A1E3D"),[("I shout in space. Can my friend outside hear me?",3.4,"SHOUTING IN SPACE","CAN YOU HEAR IT?",d(0),"q"),("No! Total silence.",1.2,"NO!","TOTAL SILENCE",d(1),"r"),("Sound needs something to shake, like air or water. Empty space has nothing to carry it.",.4,"SOUND NEEDS","SOMETHING TO SHAKE",d(1),"h")],(540,1660,.36))
def candles():
    def ca(c,x,h,lit,t): c.rectangle(x-32,1180-h,64,h);c.set_source_rgb(*PK);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(9);c.stroke();ln(c,x,1180-h,x,1160-h,INK,7);(ell(c,x,1130-h+4*math.sin(t*9+x),15,28,OG,INK,6),ell(c,x,1138-h,7,14,Y)) if lit else 0
    def d(m): return lambda c,t,u,L:([ca(c,108+96*i,(340-300*(sm(u/1.8) if m==1 else (m>1)) if (i not in(2,5,8)) else 340),(i not in(2,5,8) or 0) and (m<1 or u<1.7) and m<2,t) for i in range(10) if not(m and i not in(2,5,8) and (m>1 or u>1.8))],ln(c,50,1186,1030,1186,INK,14))
    return G(("fade","3D2B4F","1E1430"),[("Ten candles burn all night. The wind blows out three.",.2,"10 CANDLES","3 BLOWN OUT",d(0),""),("How many candles are left in the morning?",3.6,"HOW MANY ARE","LEFT?",d(0),"q"),("Three! Not seven.",1.8,"THREE!","NOT 7",d(1),"r"),("The burning ones melted away. Only the three that went out are still there.",.4,"THE REST","MELTED",d(2),"h")],(540,1610,.42))
def cards():
    f=math.factorial(52);assert 8e67<f<8.1e67
    def cd_(c,x,y,r,s): c.save();c.translate(x,y);c.rotate(r);rr(c,-90,-130,180,260,22);c.set_source_rgb(*WH);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(10);c.stroke();item(c,"h",0,0,1.05) if s else star(c,0,5,60,DK);c.restore()
    fan=lambda c,t,u,L:[cd_(c,540+(i-3)*95,840+18*(i-3)**2-20*math.sin(t*3+i),(i-3)*.14,i%2) for i in range(7)]
    return G(("diag","1F6B45","27784F"),[("Shuffle a pack of cards well. Has anyone ever had this same order?",3.8,"HAS THIS ORDER","EXISTED BEFORE?",fan,"q"),("Almost surely, never! In all of history.",.8,"ALMOST SURELY","NEVER!",fan,"r"),("There are more ways to order fifty two cards, than atoms in the whole Earth.",.4,"8 WITH 67 ZEROS","THAT MANY ORDERS",TT(("52 × 51 × 50",640,120,WH),("× ... × 2 × 1",800,120,WH),("> ATOMS IN EARTH",1000,92,Y),gap=.6),"h")])
def avg():
    assert abs(120/(60/30+60/60)-40)<1e-9
    def road(c,p,v): c.rectangle(0,900,1080,170);c.set_source_rgb(*hx("4A4F5C"));c.fill();[(c.rectangle((i*160),978,90,14),c.set_source_rgb(*WH),c.fill()) for i in range(7)];x=130+820*p;rr(c,x-110,860,220,80,26);c.set_source_rgb(*RED);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(11);c.stroke();rr(c,x-62,800,124,70,26);c.set_source_rgb(*hx("BFE4F5"));c.fill_preserve();c.set_source_rgb(*INK);c.stroke();[ell(c,x+s*62,944,34,34,DK,INK,8) for s in(-1,1)];tx(c,v,540,650,150,Y)
    return G(("dot","4F7A3A","5A8644"),[("I drive to work at thirty. I come back at sixty.",.3,"GO: 30 km/h","BACK: 60 km/h",lambda c,t,u,L:road(c,sm(u/L*2) if u<L/2 else 1-sm((u/L-.5)*2.4),"30" if u<L/2 else "60"),""),("What is my average speed? Not forty five!",3.6,"AVERAGE SPEED?","NOT 45",lambda c,t,u,L:road(c,.5,"?"),"q"),("Forty! Say the road is sixty kilometres.",.4,"40 km/h!","CHECK IT",lambda c,t,u,L:road(c,.5,"40"),"r"),("Two hours there, one hour back. One hundred and twenty kilometres, in three hours.|You spend more time going slowly.",.5,"120 km","IN 3 HOURS",TT(("GO: 2 HOURS",620,100,WH),("BACK: 1 HOUR",770,100,WH),("120 ÷ 3 = 40",970,130,GN),gap=.8),"h")],(540,1640,.4))
def moonill():
    def mo(c,x,y,r=80): ell(c,x,y,r,r,hx("FFF1C2"),INK,9);[ell(c,x+a,y+b,q,q,hx("E3D29B")) for a,b,q in((-24,-20,14),(24,14,18),(-8,34,10))]
    def d(m):
        def g(c,t,u,L):
            c.rectangle(0,440,1080,860);c.set_source_rgb(*hx("26305E"));c.fill();mo(c,840,590)
            for x,h in((0,120),(130,200),(270,90),(400,150),(560,80),(700,170),(850,110),(980,190)): c.rectangle(x,1300-h,125,h);c.set_source_rgb(*hx("0E1330"));c.fill()
            p=sm((u-.3)/1.) if m==1 else 0;mo(c,330+300*p,1120-530*p)
            if m==1 and p>.95: tx(c,"SAME!",730,760,100,Y,pop(u,1.4))
        return g
    return G(("fade","0F1535","2A2F5F"),[("The moon looks huge near the ground. Is it really bigger there?",3.4,"IS THE LOW","MOON BIGGER?",d(0),"q"),("No! Move it up, and they match.",1.2,"SAME SIZE!","EVERY TIME",d(1),"r"),("Try it. Cover the moon with your thumb, low and high. Your brain still argues about why!",.4,"TRY IT WITH","YOUR THUMB",d(0),"h")],(540,1610,.42))
def noshadow():
    def d(m):
        def g(c,t,u,L):
            c.rectangle(0,1130,1080,180);c.set_source_rgb(*hx("D9B878"));c.fill();p=(.62*sm(u/L*1.2) if m==0 else sm(.55+u*.6));a=math.pi*(.88-.38*p);sx,sy=540+430*math.cos(a),1130-600*math.sin(a);sun(c,sx,sy,66,t);s=-(sx-540)/max(60,1130-sy)*210
            ell(c,540+s/2,1145,abs(s)/2+42,16,hx("7A6236"));rr(c,500,900,80,240,30);c.set_source_rgb(*OG);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(11);c.stroke();hd(c,540,850,.36)
        return g
    return G(("fade","5FB4E5","BFE4F5"),[("Can your shadow disappear, on a sunny day?",3.6,"CAN YOUR SHADOW","DISAPPEAR?",d(0),"q"),("In Malaysia, yes! Twice a year.",1.,"IN MALAYSIA:","YES!",d(1),"rp"),("Near the equator, the sun passes exactly overhead. In Kuala Lumpur, look around the end of March, and in mid September.",.4,"SUN OVERHEAD","NO SHADOW",d(1),"h")],(200,1680,.34))
def butterfly():
    def b(c,x,y,k,t,f=0):
        c.save();c.translate(x,y);c.scale(k,k);w=.75+.25*abs(math.sin(t*4))
        for s in(-1,1): ell(c,s*130*w,-80,120*w,120,PK,INK,12);ell(c,s*110*w,95,90*w,90,OG,INK,12);ell(c,s*130*w,-80,45*w,50,Y)
        ell(c,0,0,28,150,DK);[ln(c,s*8,-140,s*60,-230,INK,9) for s in(-1,1)];[ln(c,s*14,40+q*32,s*95,190+q*22,(GN if f else INK),12) for s in(-1,1) for q in range(3)];c.restore()
    return G(("wave","5C9E57","66AA61"),[("What does a butterfly use to taste its food?",3.4,"HOW DOES IT","TASTE?",lambda c,t,u,L:(b(c,540,730,1.,t),O(["TONGUE","WINGS","FEET"],None,1000,110,60,14)(c,t,u,L)),"q"),("Its feet! It lands, and tastes.",1.,"ITS FEET!","NO SHOES NEEDED",lambda c,t,u,L:b(c,540,850,1.35,t,1),"rp"),("It checks if a leaf is good for its babies to eat, just by standing on it.",.4,"TASTE THE LEAF","BY STANDING",lambda c,t,u,L:(ell(c,540,1190,380,80,GN,INK,12),b(c,540,840,1.3,t,1)),"h")],(540,1690,.34))
def m1089():
    for a in range(100,1000):
        r=int(str(a)[::-1])
        if abs(a//100-a%10)>=2: d=abs(a-r);assert d+int(str(d).zfill(3)[::-1])==1089
    return G(("ray","204B6B","275678"),[("Pick any three digits, getting smaller. Like, seven five two.",1.6,"PICK 3 DIGITS","GETTING SMALLER",TT(("752",850,300,Y)),""),("Turn it around, and take it away. You get four nine five.",1.4,"FLIP IT","AND SUBTRACT",TT(("752",620,150,Y),("- 257",790,150,WH),("= 495",970,150,GN),gap=.9),""),("Turn that around too, and add.",3.,"FLIP AGAIN","AND ADD",TT(("495",620,150,GN),("+ 594",790,150,WH),("= ?",970,170,RED),gap=.8),"q"),("One thousand and eighty nine! I knew it.",.8,"1089!","ALWAYS",TT(("1089",860,320,Y)),"rp"),("It works for any three digits that go down. Try it on a friend!",.5,"TRY IT ON","A FRIEND",TT(("841 GIVES 1089",680,110,WH),("963 GIVES 1089",840,110,WH),("520 GIVES 1089",1000,110,WH),gap=.4),"h")],(830,1610,.43))
def ropes45():
    def rp(c,y,a,b,t):
        if b>a: ln(c,150+780*a,y,150+780*b,y,hx("D9B878"),34)
        [(ell(c,150+780*q,y-24+5*math.sin(t*11+q),24,42,OG,INK,7),ell(c,150+780*q,y-14,11,20,Y)) for q,on in((a,a>0 or 1),(b,1)) if on and 0]
        return
    fl=lambda c,q,y,t:(ell(c,150+780*q,y-24+5*math.sin(t*11+q),24,42,OG,INK,7),ell(c,150+780*q,y-14,11,20,Y))
    def d(m):
        def g(c,t,u,L):
            if m==0: rp(c,700,0,1,t);rp(c,1000,0,1,t);tx(c,"60 MIN",540,600,70);tx(c,"60 MIN",540,900,70)
            else:
                p=min(1,u/(L-.7));a=min(1,p/.667);b=max(0,(p-.667)/.333)
                if a<1: rp(c,700,.5*a,1-.5*a,t);fl(c,.5*a,700,t);fl(c,1-.5*a,700,t)
                if b<1: lo=.5*a+.25*b;hi=1-.25*b;rp(c,1000,lo,hi,t);fl(c,lo,1000,t);(fl(c,hi,1000,t) if b>0 else 0)
                tx(c,f"{int(45*p)} MIN",540,1240,130,Y)
        return g
    return G(("grid","5A3420","673D27"),[("Each rope burns for one hour, but not evenly.",.2,"EACH ROPE","= 1 HOUR",d(0),""),("How do you measure forty five minutes?",3.8,"MEASURE","45 MINUTES?",d(0),"q"),("Light both ends of rope one, and one end of rope two.|When the first is gone, light the other end of rope two.",.8,"3 ENDS FIRST","THEN THE 4TH",d(1),"r"),("Two flames burn it twice as fast. Thirty minutes, plus fifteen.",.4,"30 + 15","= 45!",TT(("BOTH ENDS",700,130,WH),("= HALF THE TIME",870,100,Y)),"p")],(540,1640,.4))
def cloud():
    def cl_(c,x,y,k): [ell(c,x+a*k,y+b*k,r*k,r*k*.82,WH) for a,b,r in((-200,30,130),(-70,-50,170),(110,-40,160),(230,40,115),(0,50,180))]
    def el(c,x,y,k): c.save();c.translate(x,y);c.scale(k,k);ell(c,0,0,95,65,GY,INK,10);ell(c,-90,-22,48,44,GY,INK,10);[(c.rectangle(q-14,40,28,60),c.set_source_rgb(*GY),c.fill_preserve(),c.set_source_rgb(*INK),c.set_line_width(8),c.stroke()) for q in(-50,45)];c.move_to(-128,-10);c.curve_to(-165,20,-160,60,-140,75);c.set_source_rgb(*INK);c.set_line_width(20);c.stroke();ell(c,-100,-30,6,7,INK);c.restore()
    return G(("fade","4FA0DB","A9DBF5"),[("How heavy is a normal, fluffy cloud?",3.6,"HOW HEAVY IS","A CLOUD?",lambda c,t,u,L:cl_(c,540+20*math.sin(t),850,1.3),"q"),("Around five hundred tonnes! Like one hundred elephants.",1.,"500 TONNES!","100 ELEPHANTS",lambda c,t,u,L:(cl_(c,540,650,1.),[el(c,190+180*(i%5),960+150*(i//5),.8*pop(u,.3+i*.08)) for i in range(15)]),"r"),("It floats, because the water is spread out in tiny, tiny drops over a huge space.",.4,"TINY DROPS","FALL VERY SLOWLY",lambda c,t,u,L:(cl_(c,540,850,1.3),[ell(c,300+(i*83)%480,760+(i*47)%190,6,6,BL) for i in range(26)]),"h")],(540,1650,.38))
def rainbow():
    RB=[RED,OG,Y,GN,BL,hx("7B4FD0")]
    def d(m):
        def g(c,t,u,L):
            c.save();c.rectangle(0,440,1080,860);c.clip();c.set_source_rgb(*hx("A9DDF5"));c.paint();cy=1090-230*(sm(u/1.5) if m==1 else (m>1))
            for i,q in enumerate(RB): ring(c,540,cy,370-i*30,q,32)
            g_=1090+ (400*(sm(u/1.5)) if m==1 else 400*(m>1))
            c.rectangle(0,g_,1080,400);c.set_source_rgb(*hx("5DB35F"));c.fill();c.restore()
            if m: poly(c,[(430,cy),(620,cy-22),(680,cy),(620,cy+22)],WH,9);poly(c,[(540,cy),(500,cy+90),(545,cy+90),(590,cy)],WH,9);poly(c,[(440,cy),(410,cy-50),(445,cy-50),(475,cy)],WH,9)
        return g
    return G(("wave","5B7FB8","658AC4"),[("What is the real shape of a rainbow?",3.4,"WHAT SHAPE IS","A RAINBOW?",d(0),"q"),("A full circle!",1.8,"A FULL CIRCLE!","LOOK FROM ABOVE",d(1),"rp"),("The ground hides the bottom half. From a plane, you can sometimes see it all.",.4,"THE GROUND","HIDES HALF",d(2),"h")],(540,1640,.4))
def socks():
    def so(c,x,y,k,f): c.save();c.translate(x,y);c.scale(k,k);c.move_to(-50,-120);c.line_to(50,-120);c.line_to(50,30);c.curve_to(120,50,150,70,140,110);c.curve_to(130,140,-20,140,-50,90);c.close_path();c.set_source_rgb(*f);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(12);c.stroke();c.rectangle(-50,-120,100,34);c.set_source_rgb(*WH);c.fill_preserve();c.set_source_rgb(*INK);c.stroke();c.restore()
    dk=lambda c,t,u,L:[so(c,150+185*(i%5)+(i//5%2)*30,590+190*(i//5),.62,hx("3A3A48")) for i in range(20)]
    return G(("fade","20202C","111118"),[("Ten red socks, ten blue socks, and no light.",.2,"10 RED, 10 BLUE","TOTAL DARKNESS",lambda c,t,u,L:[so(c,150+185*(i%5)+(i//5%2)*30,590+190*(i//5),.62,RED if i%2 else BL) for i in range(20)],""),("How many must you take, to be sure of a pair?",3.8,"HOW MANY FOR","A SURE PAIR?",dk,"q"),("Only three!",1.,"ONLY 3!","NOT 11",lambda c,t,u,L:[so(c,240+290*i,860,1.15*pop(u,i*.3),[RED,BL,RED][i]) for i in range(3)],"rp"),("Two colours, three socks. At least two must match. Mathematicians call it the pigeonhole rule.",.4,"2 COLOURS, 3 SOCKS","TWO MUST MATCH",lambda c,t,u,L:[so(c,240+290*i,860,1.15,[RED,BL,RED][i]) for i in range(3)],"h")])
def caesar():
    A="CBOBOB";B="".join(chr(ord(z)-1) for z in A);assert B=="BANANA"
    def d(m): return lambda c,t,u,L:[(panel(c,55+165*i,640,150,190,CR),tx(c,z,130+165*i,735,118),(arr(c,130+165*i,900,math.pi/2,.8,Y),panel(c,55+165*i,980,150,190,Y),tx(c,B[i] if u>.2+i*.3 or m>1 else "?",130+165*i,1075,118,WH)) if m else 0) for i,z in enumerate(A)]
    return G(("dot","3A3F4F","444A5C"),[("A secret message! Can you crack the code?|Hint: go one letter back.",5.,"CRACK THE CODE","ONE LETTER BACK",d(0),"q"),("Banana! What else would I write?",1.8,"BANANA!","OF COURSE",d(1),"rp"),("Julius Caesar hid his messages like this, but he moved three letters.",.4,"CAESAR'S CODE","2,000 YEARS OLD",d(2),"h")])
def cubeant():
    assert math.isclose(math.hypot(2,1),5**.5) and 5**.5<3
    def cube(c,path,p=1):
        s=360;ox,oy=210,1210;dx,dy=170,-150;A_=(ox,oy);Bb=(ox+s,oy);C_=(ox+s,oy-s);D_=(ox,oy-s);E_=(Bb[0]+dx,Bb[1]+dy);F_=(C_[0]+dx,C_[1]+dy);H_=(D_[0]+dx,D_[1]+dy)
        poly(c,[A_,Bb,C_,D_],hx("F2C45A"),12);poly(c,[Bb,E_,F_,C_],hx("D9A43A"),12);poly(c,[D_,C_,F_,H_],hx("FFDF8A"),12);ell(c,*A_,20,20,INK);bn(c,F_[0]+30,F_[1]-40,.7)
        if path==1: ln(c,*A_,*Bb,RED,14);ln(c,*Bb,*C_,RED,14);ln(c,*C_,*F_,RED,14)
        if path==2: m=(Bb[0],Bb[1]-s/2);ln(c,*A_,*m,GN,16);ln(c,*m,*F_,GN,16)
    def flat(c,t,u,L): poly(c,[(140,1080),(540,1080),(540,680),(140,680)],hx("F2C45A"),12);poly(c,[(540,1080),(940,1080),(940,680),(540,680)],hx("D9A43A"),12);p=sm(u/1.2);ln(c,140,1080,140+800*p,1080-400*p,GN,16);ell(c,140,1080,20,20,INK);bn(c,960,640,.7)
    return G(("diag","5F6B2D","697636"),[("An ant walks on a box, to the far corner. What is the shortest way?",3.6,"SHORTEST WAY","TO THE BANANA?",lambda c,t,u,L:cube(c,0),"q"),("Not along the edges!",.6,"NOT THE EDGES","TOO LONG",lambda c,t,u,L:cube(c,1),""),("Open the box flat, and draw one straight line.",1.2,"UNFOLD IT!","STRAIGHT LINE",flat,"r"),("Fold it back. The best path crosses the middle of an edge.",.4,"CROSS AT THE","MIDDLE",lambda c,t,u,L:cube(c,2),"h")],(540,1660,.37))
def frogs():
    # two frogs each side, 5 stones: known 8 move solution, checked below
    mv=[(1,2),(3,1),(4,3),(2,4),(0,2),(1,0),(3,1),(2,3)];S=["A","A","","B","B"]
    for a,b in mv: assert S[a] and not S[b] and (b>a)==(S[a]=="A") and (abs(a-b)==1 or (abs(a-b)==2 and S[(a+b)//2]));S[b],S[a]=S[a],""
    assert S==["B","B","","A","A"]
    def fg(c,x,y,f,s): c.save();c.translate(x,y);ell(c,0,0,76,56,f,INK,11);[(ell(c,q*36,-52,26,26,f,INK,9),ell(c,q*36+8*s,-52,11,13,INK)) for q in(-1,1)];c.move_to(-34,14);c.curve_to(-14,32,14,32,34,14);c.set_source_rgb(*INK);c.set_line_width(8);c.stroke();c.restore()
    X=lambda i:140+200*i
    def d(m):
        def g(c,t,u,L):
            [ell(c,X(i),1000,88,34,GY,INK,10) for i in range(5)];S=["A","A","","B","B"];T0=(L-.5)/8;i=min(8,int(u/T0)) if m else 0
            if m==2: i=8
            for a,b in mv[:i]: S[b],S[a]=S[a],""
            mvn=None
            if m==1 and i<8: a,b=mv[i];p=sm((u-i*T0)/(T0*.8));mvn=(S[a],X(a)+(X(b)-X(a))*p,930-190*math.sin(math.pi*p));S[a]=""
            for j,k in enumerate(S):
                if k: fg(c,X(j),930,GN if k=="A" else OG,1 if k=="A" else -1)
            if mvn: fg(c,mvn[1],mvn[2],GN if mvn[0]=="A" else OG,1 if mvn[0]=="A" else -1)
            if m: tx(c,f"MOVE {min(8,i+1) if m==1 else 8}",540,620,110,Y)
        return g
    return G(("wave","2E7E8F","378A9B"),[("Green must go right, orange must go left. No turning back!|They step, or jump over one.",.2,"SWAP THE FROGS!","NO GOING BACK",d(0),""),("How many moves?",3.4,"HOW MANY","MOVES?",d(0),"q"),("Eight moves! Watch closely.",5.4,"8 MOVES","WATCH",d(1),"r"),("The secret: never put two of the same colour together, until the end.",.4,"MIX COLOURS","THEN IT WORKS",d(2),"p")],(540,1640,.4))
NAMES=[anagram,plates,sq14,polar,waterfall,div3,bulb,heart,twins,seesaw,candles,rainbow,m1089,vase,knuckle,spacesound,socks,magic,butterfly,cubeant,cloud,binary,moonill,avg,caesar,noshadow,frogs,cards,ropes45,venusday]
assert len(NAMES)==30
reg(NAMES,"sun")
if __name__=="__main__": main(dict(ALL=K.ALL),"sun")
