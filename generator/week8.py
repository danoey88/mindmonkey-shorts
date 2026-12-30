"thirty ideas for Mon 4 Jan 2027 (schools reopen)"
from lib6 import *
def study():
    d=lambda m:lambda c,t,u,L:O(["READ IT AGAIN","UNDERLINE IT","TEST YOURSELF"],m,540,190,84)(c,t,u,L)
    return G(("grid","2A4D6E","30577C"),[("School is back! What is the best way to remember a lesson?",3.6,"BEST WAY TO","REMEMBER?",d(None),"q"),("Test yourself! Close the book, and try to say it.",.8,"TEST YOURSELF!","CLOSE THE BOOK",d(2),"rp"),("Pulling a memory out makes it stronger. Reading again only feels like learning.",.4,"PULL IT OUT","IT GETS STRONGER",lambda c,t,u,L:(hd(c,540,830,.95),tx(c,"?!",800,560,190,Y,1+.05*math.sin(t*7))),"h")],(830,1620,.42))
def rgb():
    def d(m):
        def g(c,t,u,L):
            c.rectangle(0,440,1080,860);c.set_source_rgb(.03,.03,.05);c.fill();p=sm((u-.2)/1.2) if m==1 else float(m>1);c.save();c.set_operator(C.OPERATOR_ADD)
            for x,y,q in((540-250+130*p,790,(1,0,0)),(540+250-130*p,790,(0,1,0))): c.new_path();c.arc(x,y,215,0,7);c.set_source_rgb(*q);c.fill()
            if m==2: c.new_path();c.arc(540,790+205,215*pop(u,.2),0,7);c.set_source_rgb(0,0,1);c.fill()
            c.restore()
        return g
    return G(("fade","1A1A26","0E0E16"),[("Red light and green light meet. What colour do you get? Not brown!",3.4,"RED + GREEN","LIGHT = ?",d(0),"q"),("Yellow!",1.8,"YELLOW!","REALLY",d(1),"r"),("Add blue, and you get white. Your phone makes every colour from only these three.",.5,"+ BLUE = WHITE","YOUR SCREEN DOES IT",d(2),"h")],(540,1610,.42))
def half12():
    def d(m):
        def g(c,t,u,L):
            p=sm((u-.3)/1.) if m else 0;s="XII"
            for k,off in((0,-90*p),(1,150*p)):
                c.save();c.rectangle(0,(440 if k==0 else 850)+off,1080,(410 if k==0 else 400));c.clip();y=850+off
                for (a,b,x,w) in ((-150,150,330,0),): 
                    ln(c,200,y-170,420,y+170,WH,46);ln(c,420,y-170,200,y+170,WH,46);[ln(c,q,y-170,q,y+170,WH,46) for q in(560,740)]
                c.restore()
            if m and p>.9: ln(c,120,850-20,900,850-20,RED,9);tx(c,"= 7",930,650,130,Y,pop(u,1.5))
        return g
    return G(("ray","5A2D2D","653535"),[("Prove to me, that half of twelve is seven!",4.4,"HALF OF 12","IS 7?!",TT(("12",850,380,Y)),"q"),("Write twelve like the Romans did.",.9,"ROMAN 12","X I I",d(0),""),("Now cut it in half. The top is seven!",1.8,"CUT IT!","VII = 7",d(1),"rp"),("Roman five is a V, and X looks like two of them.",.4,"X = V + V","UPSIDE DOWN",d(1),"h")],(540,1640,.38))
def nine():
    D_=[(i,j) for i in range(3) for j in range(3)];W_=[(0,0),(3,0),(0,3),(0,0),(2,2)]
    cov=set()
    for (a,b),(e,f) in zip(W_,W_[1:]):
        for i,j in D_:
            if (e-a)*(j-b)==(f-b)*(i-a) and min(a,e)<=i<=max(a,e) and min(b,f)<=j<=max(b,f): cov.add((i,j))
    assert len(cov)==9
    XY=lambda q:(260+230*q[0],560+230*q[1])
    def d(m):
        def g(c,t,u,L):
            if m: 
                p=min(4,u/max(.1,L-.7)*4)
                for i in range(4):
                    k=max(0,min(1,p-i));a,b=XY(W_[i]),XY(W_[i+1])
                    if k>0: ln(c,*a,a[0]+(b[0]-a[0])*k,a[1]+(b[1]-a[1])*k,[RED,Y,GN,BL][i],20)
            [ell(c,*XY(q),32,32,WH,INK,10) for q in D_]
        return g
    return G(("dot","2F3F66","364873"),[("Join all nine dots, with four straight lines. Do not lift your pen!",5.,"9 DOTS, 4 LINES","DON'T LIFT",d(0),"q"),("Watch where I go. Outside the square!",3.,"GO OUTSIDE!","WATCH",d(1),"r"),("Nobody said stay inside. Your brain made up that rule.",.4,"YOU MADE UP","THAT RULE",lambda c,t,u,L:d(1)(c,t,99,L),"p")],(180,1660,.36))
def flip10():
    U_=[(-r/2+i,r) for r in range(4) for i in range(r+1)];M_={(0,0):(0,4),(-1.5,3):(-1.5,1),(1.5,3):(1.5,1)};T_=[M_.get(q,q) for q in U_];W_={(-r/2+i,4-r) for r in range(4) for i in range(r+1)};assert set(T_)==W_
    def d(m):
        def g(c,t,u,L):
            for q in U_:
                n=list(M_).index(q) if q in M_ else None;p=0 if n is None or m==0 else sm((u-.3-n*.7)/.6) if m==1 else 1;e=M_.get(q,q);x=q[0]+(e[0]-q[0])*p;y=q[1]+(e[1]-q[1])*p;ell(c,540+190*x,555+160*y,80,80,Y if n is None or not m else OG,INK,12);tx(c,"1",540+190*x,555+160*y,70,WH)
        return g
    return G(("wave","2C6E63","337A6E"),[("Ten coins, pointing up. Make them point down. Move only three!",4.6,"MOVE ONLY 3","POINT IT DOWN",d(0),"q"),("Just the three corners!",2.,"THE CORNERS!","WATCH",d(1),"r"),("The seven coins in the middle belong to both triangles. So leave them alone.",.4,"7 STAY","3 MOVE",d(2),"h")],(540,1650,.38))
def weigh():
    def co(c,x,y,f=Y): ell(c,x,y,52,52,f,INK,10)
    def sc(c,a,L_,R__): 
        c.save();c.translate(540,820);ln(c,0,0,0,300,GY,24);poly(c,[(-120,320),(120,320),(70,280),(-70,280)],GY,10);c.rotate(a);ln(c,-330,0,330,0,INK,24);c.restore()
        for s,Q_ in((-1,L_),(1,R__)): x=540+s*330*math.cos(a);y=820+s*330*math.sin(a);ell(c,x,y+90,150,26,hx("C0C4CC"),INK,9);ln(c,x,y,x-120,y+85,INK,5);ln(c,x,y,x+120,y+85,INK,5);[co(c,x+(i-(len(Q_)-1)/2)*96,y+40,f) for i,f in enumerate(Q_)]
    return G(("diag","5D4A7A","685486"),[("Eight coins. One is a little heavier. You have a balance.",.2,"8 COINS","1 IS HEAVIER",lambda c,t,u,L:[co(c,200+225*(i%4),760+220*(i//4)) for i in range(8)],""),("What is the fewest times you must weigh?",3.8,"FEWEST","WEIGHINGS?",lambda c,t,u,L:[co(c,200+225*(i%4),760+220*(i//4)) for i in range(8)],"q"),("Only two! First, three against three.",.8,"ONLY 2!","3 AGAINST 3",lambda c,t,u,L:sc(c,-.16*sm(u/.9),[OG]+[Y]*2,[Y]*3),"r"),("Take the heavy three. Weigh one against one. Equal? Then it is the other one.",.5,"THEN 1 AGAINST 1","GOT IT",lambda c,t,u,L:sc(c,-.16*sm(u/.9),[OG],[Y]),""),("And if three and three are equal, just weigh the last two.",.4,"EQUAL?","WEIGH THE LAST 2",lambda c,t,u,L:sc(c,-.16*sm((u-.4)/.9),[OG],[Y]),"h")],(540,1660,.37))
def mary():
    N=["NANA","NENE","NINI","NONO","?"];hs=lambda m:lambda c,t,u,L:[(hd(c,[230,540,850,385,695][i],[620,620,620,980,980][i],.4,cap=[PK,Y,GN,BL,RED][i],look=math.sin(t*2+i)),tx(c,N[i] if i<4 or not m else "MARY",[230,540,850,385,695][i],[770,770,770,1130,1130][i],64,Y if i==4 else WH)) for i in range(5)]
    return G(("dot","8A4F2A","955A34"),[("Mary's father has five daughters. Nana, Nene, Nini, Nono, and?",4.,"MARY'S DAD HAS","5 DAUGHTERS",hs(0),"q"),("Not Nunu. It is Mary!",1.,"MARY!","NOT NUNU",hs(1),"rp"),("Your brain followed the pattern, and forgot the first word. Listen to the start!",.4,"PATTERNS PULL","READ THE START",hs(1),"h")],(540,1630,.42))
def hotel():
    assert 27==25+2 and 25+3+2==30
    return G(("fade","5B2E2E","331818"),[("Three friends pay ten ringgit each. Thirty. But the room is only twenty five.",.2,"PAID: RM30","ROOM: RM25",TT(("10 + 10 + 10 = 30",820,100,WH),("ROOM = 25",970,110,Y),gap=1.4),""),("They get one ringgit each. The helper keeps two.|So they paid twenty seven, plus two, is twenty nine!",.2,"27 + 2 = 29","HMM...",TT(("BACK: 1 + 1 + 1",680,100,WH),("HELPER: 2",820,100,WH),("27 + 2 = 29 ?!",1010,140,RED),gap=1.3),""),("Where is the missing ringgit?",4.,"WHERE IS","THE RM1?",TT(("RM1",850,320,Y)),"q"),("Nowhere! The two is already inside the twenty seven.",1.,"NOTHING IS","MISSING!",TT(("27 = 25 + 2",780,140,GN),("ROOM + HELPER",930,84,WH),gap=.5),"rp"),("Take it away, do not add it. Bad questions make smart people confused!",.4,"DON'T ADD IT","IT'S INSIDE",TT(("25 + 2 + 3 = 30",850,120,GN)),"h")],(540,1610,.42))
def odds():
    assert all(sum(range(1,2*k,2))==k*k for k in range(1,9));CO=[RED,OG,Y,GN,BL]
    def d(k_): 
        def g(c,t,u,L):
            k=k_ if k_ else min(5,int(u/max(.1,L-.6)*5)+1)
            for i in range(5):
                for j in range(5):
                    q=max(i,j)
                    if q<k: panel(c,240+122*i,470+122*(4-j),112,112,CO[q])
            tx(c," + ".join(str(2*q+1) for q in range(k))+(f" = {k*k}" if k_!=1 or 1 else ""),540,1180,84,WH)
        return g
    return G(("grid","374151","404A5B"),[("One, plus three, plus five, plus seven, plus nine. Fast!",4.,"1+3+5+7+9","= ?",TT(("1+3+5+7+9",850,150,Y)),"q"),("Twenty five! Look, every odd number wraps around the last square.",2.6,"25!","IT GROWS SQUARES",d(0),"r"),("Five odd numbers make a five by five square. Ten of them make one hundred!",.4,"5 NUMBERS = 5 × 5","10 = 100",d(5),"p")],(540,1620,.42))
def pi_():
    def d(m):
        def g(c,t,u,L):
            r=100;x0=130;p=sm((u-.3)/3.) if m==1 else float(m>1);x=x0+2*math.pi*r*p if 0 else x0+2*r*math.pi*p;ln(c,60,1000,1020,1000,WH,10)
            if m: [ (ln(c,x0+2*r*i,1040,x0+2*r*i,1090,Y,10),tx(c,i,x0+2*r*i,1140,70)) for i in range(4)];ln(c,x0,1000,x,1000,RED,20)
            ell(c,x,1000-r,r,r,CR,INK,12);a=2*math.pi*p+math.pi/2;ln(c,x,1000-r,x+r*math.cos(a),1000-r+r*math.sin(a),RED,14);ln(c,x-r,1000-r,x+r,1000-r,BL,8) if m==0 else 0
            if m==0: tx(c,"WIDTH = 1",330,700,70,Y)
        return g
    return G(("wave","2F5F4A","366B54"),[("This wheel is one wide. It rolls exactly one turn. How far does it go?",3.4,"1 WIDE, 1 TURN","HOW FAR?",d(0),"q"),("A little more than three!",2.4,"3.14159...","A BIT MORE THAN 3",d(1),"r"),("This number is pi. It is the same for a coin, a wheel, and a planet. And it never ends.",.4,"THIS IS PI","SAME FOR ALL CIRCLES",d(2),"h")],(540,1610,.42))
def pytha():
    assert 9+16==25
    def d(m):
        def g(c,t,u,L):
            s=70;x,y=470,930;tri=[(x,y),(x+4*s,y),(x,y-3*s)];poly(c,tri,WH,12)
            def grid(ox,oy,ux,uy,vx,vy,n,f,k): [poly(c,[(ox+ux*i+vx*j,oy+uy*i+vy*j),(ox+ux*(i+1)+vx*j,oy+uy*(i+1)+vy*j),(ox+ux*(i+1)+vx*(j+1),oy+uy*(i+1)+vy*(j+1)),(ox+ux*i+vx*(j+1),oy+uy*i+vy*(j+1))],f,5) for i in range(n) for j in range(n) if i*n+j<k]
            grid(x,y,s,0,0,s,4,BL,16);grid(x,y,0,-s,-s,0,3,GN,9)
            hx_,hy=tri[2][0]-tri[1][0],tri[2][1]-tri[1][1];e=(hx_/5,hy/5);n=(-hy/5*-1,-hx_/5*1) ;n=(-e[1],e[0]);n=n if n[1]<0 else (e[1],-e[0])
            if m: grid(tri[1][0],tri[1][1],e[0],e[1],n[0],n[1],5,OG,min(25,int(u/max(.1,L*.7)*25)+1) if m==1 else 25)
            tx(c,"9",x-1.5*s,y-1.5*s,90);tx(c,"16",x+2*s,y+2*s,90)
            if m==0: tx(c,"?",x+3.4*s,y-3.4*s,150,RED)
            else: tx(c,"25",tri[1][0]+e[0]*2.5+n[0]*2.5,tri[1][1]+e[1]*2.5+n[1]*2.5,100,WH,pop(u,1.))
        return g
    return G(("diag","3F4A5A","495567"),[("Nine green tiles, sixteen blue. How many fill the slanted side?",3.8,"9 AND 16","THE LONG SIDE?",d(0),"q"),("Twenty five! Exactly nine plus sixteen.",1.8,"25!","9 + 16",d(1),"rp"),("It works for every triangle with a square corner. Builders use it to make straight walls.",.4,"PYTHAGORAS","EVERY SQUARE CORNER",d(2),"h")],(540,1690,.34))
def sunearth():
    assert 1.2e6<109**3<1.35e6
    return G(("fade","1B0F2E","432150"),[("How many Earths fit inside the sun?",3.6,"EARTHS INSIDE","THE SUN?",lambda c,t,u,L:(sun(c,430,860,300,t),earth(c,930,860,30)),"q"),("More than one million!",1.2,"OVER 1 MILLION!","NOT A TYPO",lambda c,t,u,L:(sun(c,540,860,330,t),[ell(c,540+q*math.cos(a),860+q*math.sin(a),9,9,BL) for i in range(int(min(1,u/1.)*420)) for q,a in [(15*math.sqrt(i),i*2.4)]]),"r"),("The sun is one hundred and nine Earths wide. And one hundred and nine cubed is huge!",.4,"109 EARTHS WIDE","109 × 109 × 109",lambda c,t,u,L:(sun(c,540,860,330,t),tx(c,"109",540,860,220,WH)),"h")],(540,1640,.4))
def eightmin():
    def d(m):
        def g(c,t,u,L):
            sun(c,130,860,110 if 0 else 95,t*(m!=2));earth(c,930,860,72);p=(u*.35)%1 if m!=1 else min(1,u/max(.1,L-.5));x=270+560*p;[ell(c,x-i*26,860,15-i*3,15-i*3,Y) for i in range(4)];tx(c,"8 MIN 20 SEC",540,1080,100,Y,pop(u,.3)) if m==1 else 0
        return g
    return G(("fade","0B0F26","252B58"),[("If the sun went dark right now, when would you notice?",3.8,"SUN GOES OUT.","WHEN DO YOU KNOW?",d(0),"q"),("After about eight minutes!",1.8,"8 MINUTES LATER","NOT AT ONCE",d(1),"r"),("Light is the fastest thing there is, but the sun is very far away. You always see it as it was, eight minutes ago.",.4,"YOU SEE","THE PAST",d(0),"h")],(540,1610,.42))
def nose():
    def d(m): return lambda c,t,u,L:(hd(c,540,820,1.15),(ell(c,540,900,70,50,SKN,INK,11),ln(c,600,920,860,1080,SKN,60)) if m else 0,[tx(c,s,x,y,90,Y,pop(u,.2)) for s,x,y in(("?",220,560),("?",870,560))] if m==1 else 0)
    return G(("ray","A8503A","B25B45"),[("Hold your nose, and eat a sweet. What happens to the taste?",3.6,"HOLD YOUR NOSE","AND EAT A SWEET",d(1),"q"),("Most of the flavour is gone! Now let go. Wow, it is back!",.9,"FLAVOUR GONE!","LET GO: IT'S BACK",d(0),"rp"),("Your tongue knows sweet, salty, sour, bitter and savoury. Your nose does the rest.",.5,"TONGUE: 5 TASTES","NOSE: THE REST",O(["SWEET  SALTY","SOUR  BITTER","SAVOURY"],None,520,190,84),""),("That is why food is boring when you have a cold.",.4,"BLOCKED NOSE","BORING FOOD",d(1),"")],(180,1690,.32))
def brainp():
    def br(c,x,y,k): c.save();c.translate(x,y);c.scale(k,k);[ell(c,a,b,r,r*.9,hx("F29CB0"),INK,12) for a,b,r in((-110,30,110),(110,30,110),(-70,-70,110),(70,-70,110))];ell(c,0,0,170,120,hx("F29CB0"));[(c.move_to(a,b),c.curve_to(a+40,b-50,a+70,b+40,a+110,b-10),c.set_source_rgb(*hx("C96A82")),c.set_line_width(12),c.stroke()) for a,b in((-160,-50),(30,-70),(-140,50),(20,50))];c.restore()
    def d(m):
        def g(c,t,u,L):
            br(c,540,720,1.35+.04*math.sin(t*4))
            if m:
                for i,(s,p,f) in enumerate((("WEIGHT",.02,BL),("ENERGY",.2,OG))): y=1020+140*i;rr(c,340,y,640,90,24);c.set_source_rgb(*CR);c.fill();rr(c,340,y,max(26,640*p*pop(u,.2+i*.5)),90,13);c.set_source_rgb(*f);c.fill();tx(c,s,185,y+45,58);tx(c,f"{int(p*100)}%",640,y+45,72,Y)
        return g
    return G(("wave","513A74","5B4480"),[("Your brain is only two percent of your weight. How much of your energy does it use?",3.4,"YOUR BRAIN USES","HOW MUCH ENERGY?",d(0),"q"),("About twenty percent! Hungry little thing.",1.2,"ABOUT 20%!","SO HUNGRY",d(1),"rp"),("And it works all night too, sorting what you learned today. So sleep well!",.4,"IT WORKS WHILE","YOU SLEEP",d(1),"h")],(540,1650,.38))
def palin():
    S_="WAS IT A CAR OR A CAT I SAW";q=S_.replace(" ","");assert q==q[::-1]
    def row(c,s,y,z,hl=-1): [tx(c,k,540+(i-(len(s)-1)/2)*z*.95,y,z,Y if hl>=0 and (i==hl or i==len(s)-1-hl) else WH) for i,k in enumerate(s)]
    return G(("dot","2D5A6B","346678"),[("What is special about this sentence? Was it a car, or a cat I saw?",4.,"WHAT IS SPECIAL","HERE?",TT(("WAS IT A CAR",760,120,WH),("OR A CAT I SAW",930,120,WH)),"q"),("Read it backwards. It is the same!",2.6,"SAME BACKWARDS!","WOW",lambda c,t,u,L:(lambda k:(row(c,q[:10],760,96) if 0 else [tx(c,z,140+100*(i%9) if i<9 else 90+100*(i-9),760 if i<9 else 930,100,Y if i in(k,len(q)-1-k) else WH) for i,z in enumerate(q)]))(int(u*3)%10),"r"),("Words like this are palindromes. Level, noon, and racecar. Can you find one more?",.6,"PALINDROMES","FIND ANOTHER",TT(("LEVEL",660,140,WH),("NOON",830,140,WH),("RACECAR",1000,140,Y),gap=.6),"h")])
def feathers():
    def d(m):
        def g(c,t,u,L):
            c.save();c.translate(540,900);ln(c,0,0,0,270,GY,26);poly(c,[(-130,300),(130,300),(70,250),(-70,250)],GY,10);a=.0;ln(c,-300,0,300,0,INK,24)
            c.restore()
            [ell(c,x,1000,200,30,hx("C0C4CC"),INK,9) for x in(240,840)]
            for i in range(26): r_=random.Random(i);c.save();c.translate(240+r_.uniform(-140,140),940-r_.uniform(0,330));c.rotate(r_.uniform(-1.4,1.4));ell(c,0,0,18,62,WH,INK,6);c.restore()
            c.rectangle(770,880,140,110);c.set_source_rgb(*hx("6B7280"));c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(12);c.stroke()
            tx(c,"1 kg",240,1100,84,Y);tx(c,"1 kg",840,1100,84,Y);tx(c,"FEATHERS",240,1190,58);tx(c,"IRON",840,1190,58)
        return g
    return G(("diag","4A6B7C","547788"),[("One kilo of feathers, or one kilo of iron. Which is heavier?",3.4,"WHICH IS","HEAVIER?",d(0),"q"),("The same! One kilo is one kilo.",.9,"THE SAME!","1 kg = 1 kg",d(1),"r"),("You thought about one feather and one lump. Size fools us. Iron just packs more into less space.",.4,"BIG IS NOT","HEAVY",d(1),"h")],(540,1640,.4))
def mobius():
    def pt(a,v,t): r=1+v*math.cos(a/2)*.42;x,y,z=r*math.cos(a),r*math.sin(a),v*.42*math.sin(a/2);y,z=y*math.cos(1.0)-z*math.sin(1.0),y*math.sin(1.0)+z*math.cos(1.0);return 540+300*x,850+300*y,z
    def band(c,t,ant=None):
        n=72;Q_=[]
        for i in range(n):
            a,b=i*2*math.pi/n,(i+1)*2*math.pi/n;P=[pt(a,-1,t),pt(b,-1,t),pt(b,1,t),pt(a,1,t)];Q_.append((sum(p[2] for p in P),P,i))
        for z,P,i in sorted(Q_,key=lambda q:q[0]): poly(c,[p[:2] for p in P],[hx("FFB52E"),hx("F29A1F")][i%2],0);[ln(c,*P[j][:2],*P[k][:2],INK,9) for j,k in((0,1),(3,2))]
        if ant is not None:
            x,y,_=pt(ant,0,t);ell(c,x,y,22,16,DK);ell(c,x+22,y-6,12,12,DK)
            for i in range(int(ant/.16)): q=pt(i*.16,0,t);ell(c,q[0],q[1],6,6,RED)
    return G(("fade","1F4E5F","102B36"),[("Take a strip of paper, twist it once, and glue the ends.|How many sides does it have?",3.4,"TWIST AND GLUE.","HOW MANY SIDES?",lambda c,t,u,L:band(c,t),"q"),("Only one! Watch the ant.",3.,"ONLY 1 SIDE!","FOLLOW THE ANT",lambda c,t,u,L:band(c,t,min(1,u/max(.1,L-.4))*4*math.pi),"r"),("It walks on the front and the back, without ever crossing an edge. Make one, and cut it down the middle!",.4,"A MOBIUS STRIP","TRY CUTTING IT",lambda c,t,u,L:band(c,t),"h")],(540,1640,.4))
def phi():
    def d(m):
        def g(c,t,u,L):
            rr(c,80,560,920,520,40);c.set_source_rgb(*hx("0E0E16"));c.fill();T0=.24 if m!=1 else 1.1;k=int(u/T0)%2
            if (u/T0)%1<(.8): ell(c,300 if k==0 else 780,820,62,62,Y)
            if m==1: [ring(c,x,820,86,GY,6) for x in(300,780)]
        return g
    return G(("wave","394B6B","425577"),[("Is one ball jumping, or are there two?",3.4,"1 BALL JUMPING","OR 2 BLINKING?",d(0),"q"),("Two! Look, I slow it down. Nothing moves.",2.4,"2 LIGHTS!","NOTHING MOVES",d(1),"r"),("Your brain adds the movement in between. That is how every film and cartoon works.",.4,"YOUR BRAIN ADDS","THE MOVEMENT",d(0),"h")])
def blind():
    def d(m):
        def g(c,t,u,L):
            c.rectangle(0,520,1080,620);c.set_source_rgb(*WH);c.fill();ln(c,100,830,200,830,INK,18);ln(c,150,780,150,880,INK,18);bn(c,890,830,.8)
            if m==1: tx(c,"BANANA GONE?",540,1040,70,RED)
        return g
    return G(("dot","4B4B58","555563"),[("I can make this banana vanish. Close your left eye, and look only at the plus.",1.4,"CLOSE LEFT EYE","LOOK AT THE +",d(0),""),("Hold the phone near your face. Now move it away, very slowly.",7.,"MOVE THE PHONE","SLOWLY AWAY",d(0),""),("Gone? You found your blind spot!",1.6,"YOUR BLIND SPOT!","TRY AGAIN",d(1),"r"),("Every eye has a small hole, where the nerve goes out. Your brain hides it from you.",.4,"EVERY EYE","HAS ONE",d(0),"h")])
def decimals():
    assert .9>.11
    def b(c,t,u,L): [(rr(c,120,560+280*i,840,130,24),c.set_source_rgb(*CR),c.fill(),rr(c,120,560+280*i,max(50,840*v*sm(u/1.)),130,24),c.set_source_rgb(*f),c.fill(),tx(c,s,540,760+280*i-15,84)) for i,(v,f,s) in enumerate(((.9,GN,"0.9 = 0.90"),(.11,RED,"0.11")))]
    return G(("grid","5C3B5C","674467"),[("Which is bigger? Zero point nine, or zero point one one?",3.6,"0.9 OR 0.11?","WHICH IS BIGGER",TT(("0.9",700,230,Y),("0.11",1000,230,WH)),"q"),("Zero point nine! By far.",1.4,"0.9!","BY FAR",b,"rp"),("More digits does not mean more. Think of money. Ninety sen, or eleven sen?",.4,"90 SEN","OR 11 SEN?",TT(("RM0.90",700,190,Y),("RM0.11",980,190,WH)),"h")],(830,1610,.43))
def burger():
    assert 1/3>1/4
    def cut(c,x,y,n,f,k=1): 
        ell(c,x,y,190,190,hx("D79A4B"),INK,12);c.new_path();c.move_to(x,y);c.arc(x,y,190,-math.pi/2,-math.pi/2+2*math.pi/n*k);c.close_path();c.set_source_rgb(*f);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(12);c.stroke();[ln(c,x,y,x+190*math.cos(-math.pi/2+i*2*math.pi/n),y+190*math.sin(-math.pi/2+i*2*math.pi/n),INK,8) for i in range(n)]
    d=lambda m:lambda c,t,u,L:((cut(c,290,800,3,GN),cut(c,790,800,4,RED)) if m else (ell(c,290,800,190,190,hx("D79A4B"),INK,12),ell(c,790,800,190,190,hx("D79A4B"),INK,12)),tx(c,"1/3",290,1090,150,Y),tx(c,"1/4",790,1090,150,WH))
    return G(("ray","7C5A1F","876528"),[("One third of a burger, or one quarter. Which do you want?",3.6,"1/3 OR 1/4?","YOU ARE HUNGRY",d(0),"q"),("One third! It is bigger.",1.,"1/3!","MORE BURGER",d(1),"r"),("Four is more than three, but cutting into more pieces makes each one smaller.",.4,"MORE PIECES =","SMALLER PIECES",d(1),"h")],(540,1610,.42))
def camel():
    def ca(c,x,y,m):
        c.save();c.translate(x,y);f=hx("D9A45A");[ (c.rectangle(a-22,60,44,230),c.set_source_rgb(*f),c.fill_preserve(),c.set_source_rgb(*INK),c.set_line_width(12),c.stroke()) for a in(-150,-90,100,160)];c.move_to(-110,-60);c.curve_to(-70,-300,90,-300,120,-60);c.close_path();c.set_source_rgb(*(Y if m==1 else BL if m==2 else f));c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(13);c.stroke();ell(c,0,10,220,110,f,INK,13);c.move_to(190,0);c.curve_to(290,20,290,-140,280,-200);c.set_source_rgb(*INK);c.set_line_width(86);c.stroke_preserve();c.set_source_rgb(*f);c.set_line_width(62);c.stroke();ell(c,315,-215,85,52,f,INK,12);ell(c,320,-235,10,12,INK);c.restore()
    return G(("fade","E0A04A","F2D08A"),[("What is inside a camel's hump? Water?",3.4,"WHAT IS IN","THE HUMP?",lambda c,t,u,L:ca(c,480,900,0),"q"),("Not water. Fat! It is a lunch box.",1.,"FAT!","NOT WATER",lambda c,t,u,L:ca(c,480,900,1),"r"),("When there is no food, the camel uses it, and the hump gets floppy.",.4,"A LUNCH BOX","FOR THE DESERT",lambda c,t,u,L:ca(c,480,900,1),"h")],(540,1630,.4))
def flamingo():
    def fl(c,x,y,f,k=1): c.save();c.translate(x,y);c.scale(k,k);ln(c,-20,80,-20,380,INK,16);ln(c,30,80,30,220,INK,16);ln(c,30,220,-14,250,INK,16);ell(c,0,20,150,100,f,INK,13);c.move_to(110,-10);c.curve_to(230,-60,60,-160,120,-250);c.set_source_rgb(*INK);c.set_line_width(58);c.stroke_preserve();c.set_source_rgb(*f);c.set_line_width(36);c.stroke();ell(c,130,-265,50,42,f,INK,12);poly(c,[(165,-285),(235,-240),(170,-235)],DK,8);ell(c,140,-275,8,9,INK);c.restore()
    mix=lambda p:[a+(b-a)*p for a,b in zip(hx("C9C9CF"),PK)]
    return G(("wave","2B8A8A","329696"),[("Baby flamingos are grey. So how do they turn pink?",3.6,"GREY BABY,","PINK ADULT?",lambda c,t,u,L:(fl(c,290,900,hx("C9C9CF"),.7),fl(c,760,860,PK,1.)),"q"),("Their food paints them!",2.,"THEIR FOOD","PAINTS THEM!",lambda c,t,u,L:(fl(c,540,860,mix(sm(u/2.4)),1.05),[ell(c,820+30*i,1220,14,9,OG) for i in range(5)]),"rp"),("Tiny shrimp and algae have orange colour inside. No shrimp? The new feathers grow pale.",.4,"SHRIMP + ALGAE","= PINK FEATHERS",lambda c,t,u,L:fl(c,540,860,PK,1.05),"h")],(540,1670,.36))
def subit():
    r=random.Random(12);A=[(300,700),(520,820),(740,640),(420,980),(700,1000),(840,860),(600,560)];B=[(250+120*i,740+120*j) for i in range(2) for j in range(2)]+[(720,680),(840,800),(720,920)];assert len(A)==len(B)==7
    def d(P_,T0): return lambda c,t,u,L:(panel(c,100,480,880,680,DK),[ell(c,x,y,42,42,Y) for x,y in P_] if .9<u<.9+T0 else tx(c,"READY..." if u<.9 else "HOW MANY?",540,820,100))
    sh=lambda P_:lambda c,t,u,L:(panel(c,100,480,880,680,DK),[ell(c,x,y,42,42,Y) for x,y in P_])
    return G(("ray","2F5D3B","376945"),[("I show dots, for one blink. How many?",3.2,"ONE BLINK","COUNT THE DOTS",d(A,.45),"q"),("Seven! Hard? Try again.",.6,"SEVEN!","TOO FAST?",sh(A),"r"),("Now look at this one.",2.4,"AGAIN","ONE BLINK",d(B,.45),""),("Also seven, but easy! Four and three.|Your brain sees up to four at once, without counting. So make groups!",.5,"4 + 3 = EASY","MAKE GROUPS",sh(B),"h")])
def keyfit():
    r=random.Random(3);T_=[[r.choice((30,60,90)) for _ in range(5)] for _ in range(4)];T_[1]=[60,30,90,60,30];T_[0]=[60,30,60,90,30];T_[2]=[60,90,30,60,30];T_[3]=[30,60,90,30,60];assert len({tuple(z) for z in T_})==4
    def key(c,x,y,h,f,k=1): c.save();c.translate(x,y);c.scale(k,k);ring(c,-230,0,62,INK,46);ring(c,-230,0,62,f,24);P=[(-160,-26),(250,-26),(250,26)]+[p for i,q in reversed(list(enumerate(h))) for p in((-60+62*i+48,26),(-60+62*i+48,26+q),(-60+62*i,26+q),(-60+62*i,26))]+[(-160,26)];poly(c,P,f,10);c.restore()
    def lock(c,x,y,h): rr(c,x-330,y-90,660,250,30);c.set_source_rgb(*hx("5B6473"));c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(12);c.stroke();P=[(-160,-34),(262,-34),(262,34)]+[p for i,q in reversed(list(enumerate(h))) for p in((-60+62*i+52,34),(-60+62*i+52,34+q),(-60+62*i-4,34+q),(-60+62*i-4,34))]+[(-160,34)];poly(c,[(x+a,y+b) for a,b in P],DK,6)
    def d(m): return lambda c,t,u,L:(lock(c,540,560,T_[1]),[(key(c,[310,800][i%2],[860,1140][i//2],T_[i],GN if m and i==1 else Y if not m else GY,.8),tx(c,"ABCD"[i],[90,580][i%2],[790,1070][i//2],72)) for i in range(4)])
    return G(("diag","63442C","6E4E35"),[("Only one key opens this lock. Which one?",5.,"WHICH KEY","FITS?",d(0),"q"),("Key B!",1.4,"KEY B!","CLICK",lambda c,t,u,L:(lock(c,540,560,T_[1]),key(c,540,1000-440*sm(u/.9),T_[1],GN,1.)),"rp"),("Do not check the whole key. Compare one tooth at a time, and drop the wrong ones.",.4,"ONE TOOTH","AT A TIME",d(1),"h")],(540,1650,.38))
def bus():
    def b(c,x,y,n): rr(c,x-330,y-190,660,330,50);c.set_source_rgb(*Y);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(14);c.stroke();[(rr(c,x-290+150*i,y-140,125,120,18),c.set_source_rgb(*hx("CFE8F7")),c.fill_preserve(),c.set_source_rgb(*INK),c.set_line_width(9),c.stroke()) for i in range(4)];[hd(c,x-227+150*i,y-70,.17) for i in range(min(3,n))];[ell(c,x+s*200,y+150,62,62,DK,INK,10) for s in(-1,1)]
    d=lambda ns:lambda c,t,u,L:(lambda i:(b(c,540+10*math.sin(t*12),850,ns[i]),tx(c,["5 GET ON","2 GET OFF","7 GET ON"][i] if len(ns)==3 else "",540,1130,100,Y)))(min(len(ns)-1,int(u/L*len(ns)*1.02)))
    return G(("wave","3E6E9E","477AAC"),[("You drive a bus. Five people get on. Two get off. Then seven get on.",.4,"YOU DRIVE","A BUS",d((3,2,3)),""),("What is the driver's name?",4.,"WHAT IS THE","DRIVER'S NAME?",d((3,)),"q"),("It is you! You drive the bus.",1.,"IT'S YOU!","YOUR NAME",d((3,)),"rp"),("The numbers kept you busy, so you forgot the first word. Magicians use the same trick.",.4,"BUSY BRAIN","MISSED A WORD",d((3,)),"h")],(540,1630,.4))
def hanoi():
    mv=[]
    def h(n,a,b,k):
        if n: h(n-1,a,k,b);mv.append((n,a,b));h(n-1,k,b,a)
    h(3,0,2,1);assert len(mv)==7
    X=[200,540,880];CO=[None,Y,GN,RED]
    def dr(c,P_,fly=None):
        ln(c,40,1200,1040,1200,INK,22);[ln(c,x,760,x,1190,hx("8A5A33"),22) for x in X]
        for i in range(3):
            for j,n in enumerate(P_[i]): w=70+36*n;rr(c,X[i]-w,1130-j*76,2*w,68,28);c.set_source_rgb(*CO[n]);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(10);c.stroke()
        if fly: n,x,y=fly;w=70+36*n;rr(c,x-w,y,2*w,68,28);c.set_source_rgb(*CO[n]);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(10);c.stroke()
    def r(c,t,u,L):
        T0=(L-.5)/7;i=min(7,int(u/T0));P_=[[3,2,1],[],[]]
        for n,a,b in mv[:i]: P_[a].pop();P_[b].append(n)
        f=None
        if i<7:
            n,a,b=mv[i];p=sm((u-i*T0)/(T0*.85));y0=1130-(len(P_[a])-1)*76;y1=1130-len(P_[b])*76;P_[a].pop();x=X[a]+(X[b]-X[a])*sm((p-.25)/.5);y=y0+(640-y0)*sm(p/.3) if p<.5 else 640+(y1-640)*sm((p-.7)/.3);f=(n,x,y)
        dr(c,P_,f);tx(c,f"MOVE {min(7,i+1)}",540,560,100,Y)
    s0=lambda c,t,u,L:dr(c,[[3,2,1],[],[]])
    return G(("dot","37506B","3F5B79"),[("Move the tower to the right. One ring at a time. Never put a big ring on a small one!",.2,"MOVE THE TOWER","SMALL ON BIG ONLY",s0,""),("What is the fewest moves?",3.4,"FEWEST","MOVES?",s0,"q"),("Seven! Watch.",6.6,"7 MOVES","WATCH",r,"r"),("Every extra ring doubles the work, plus one. With sixty four rings, it takes billions of years!",.4,"4 RINGS: 15","5 RINGS: 31",lambda c,t,u,L:dr(c,[[],[],[3,2,1]]),"p")],(540,1640,.4))
def jugs():
    S_=[(0,0),(5,0),(2,3),(2,0),(0,2),(5,2),(4,3)];LB=["START","FILL THE 5","POUR INTO THE 3","EMPTY THE 3","POUR THE 2 OVER","FILL THE 5 AGAIN","TOP UP THE 3"];assert S_[-1][0]==4
    for (a,b),(e,f) in zip(S_,S_[1:]): assert (e,f) in {(5,b),(a,3),(0,b),(a,0),(a-min(a,3-b),b+min(a,3-b)),(a+min(b,5-a),b-min(b,5-a))}
    def dr(c,a,b): glass(c,300,1140,320,500,a/5 if a else .001);glass(c,790,1140,300,320,b/3 if b else .001);tx(c,"5 L",300,1210,80,Y);tx(c,"3 L",790,1210,80,Y);tx(c,f"{a:.0f}",300,900,130) if a else 0;tx(c,f"{b:.0f}",790,1000,130) if b else 0
    def r(c,t,u,L): T0=(L-.7)/6;i=min(5,int(u/T0));p=sm((u-i*T0)/(T0*.6));a=S_[i][0]+(S_[i+1][0]-S_[i][0])*p;b=S_[i][1]+(S_[i+1][1]-S_[i][1])*p;dr(c,a,b);tx(c,LB[i+1],540,540,76,WH)
    return G(("wave","5B4B8A","655596"),[("A five litre jug, and a three litre jug. I need exactly four!",4.8,"MAKE EXACTLY","4 LITRES",lambda c,t,u,L:dr(c,0,0),"q"),("Here is how. Fill, pour, empty, pour, fill, and top up!",4.4,"FOLLOW ME","6 STEPS",r,"r"),("Four litres! The space left in the small jug did the measuring.",.4,"4 LITRES!","EMPTY SPACE COUNTS",lambda c,t,u,L:dr(c,4,3),"p")],(540,1640,.4))
def cyc():
    N=142857;assert all(sorted(str(N*k))==sorted(str(N)) for k in range(1,7)) and N*7==999999
    f=lambda c,t,u,L:[(tx(c,f"× {k}",210,540+118*(k-1),84,WH,pop(u,(k-1)*L/7.5)),tx(c,N*k,660,540+118*(k-1),110,[Y,GN,PK,hx("8CC8FF"),OG,WH][k-1],pop(u,.15+(k-1)*L/7.5))) for k in range(1,7)]
    return G(("fade","3A1F52","1C0E2B"),[("This number is magic. One four two, eight five seven. Multiply it by two, by three, by four.",.4,"142857","A MAGIC NUMBER",f,""),("What do you notice?",3.8,"WHAT DO YOU","NOTICE?",lambda c,t,u,L:f(c,t,99,L),"q"),("The same six digits, going around in a circle!",1.,"SAME DIGITS!","IN A CIRCLE",lambda c,t,u,L:[tx(c,z,540+270*math.cos(i*math.pi/3-math.pi/2+t*.5),860+270*math.sin(i*math.pi/3-math.pi/2+t*.5),150,Y) for i,z in enumerate("142857")],"rp"),("Now times seven? Nine nine nine, nine nine nine! It comes from one divided by seven.",.5,"× 7 = 999999","FROM 1 ÷ 7",TT(("999999",760,200,Y),("1 ÷ 7 = 0.142857...",980,92,WH),gap=.8),"h")],(540,1650,.38))
NAMES=[study,rgb,mary,phi,nine,camel,odds,keyfit,blind,decimals,eightmin,flip10,bus,pytha,nose,weigh,burger,mobius,palin,flamingo,subit,half12,sunearth,jugs,brainp,feathers,pi_,hanoi,hotel,cyc]
assert len(NAMES)==30
reg(NAMES,"mon")
if __name__=="__main__": main(dict(ALL=K.ALL),"mon")
