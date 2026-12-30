"thirty ideas for Sat 2 Jan 2027"
from lib6 import *
def sharks():
    def tree(c,x,y,k): c.save();c.translate(x,y);c.scale(k,k);c.rectangle(-28,0,56,190);c.set_source_rgb(*hx("8A5A33"));c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(12);c.stroke();ell(c,0,-60,150,140,GN,INK,13);c.restore()
    def shark(c,x,y,k,t): c.save();c.translate(x+14*math.sin(t*3),y);c.scale(k,k);poly(c,[(-30,-70),(20,-190),(70,-60)],hx("7C93A8"),12);poly(c,[(190,0),(290,-100),(270,10),(290,100)],hx("7C93A8"),12);ell(c,0,0,230,95,hx("7C93A8"),INK,13);ell(c,-130,-25,14,14,INK);c.move_to(-200,30);c.line_to(-110,45);c.set_source_rgb(*INK);c.set_line_width(10);c.stroke();c.restore()
    q=lambda m:lambda c,t,u,L:(shark(c,300,760,.9,t),tree(c,800,740,1),tx(c,"450",300,1010,130,Y,pop(u,.2)) if m else 0,tx(c,"385",800,1010,130,WH,pop(u,.6)) if m else 0,tx(c,"MILLION YEARS",540,1140,80) if m else (tx(c,"SHARKS",300,1010,90),tx(c,"TREES",800,1010,90)))
    return G(("wave","0E5E7E","136D90"),[("Which came first on Earth? Sharks, or trees?",3.2,"WHICH IS OLDER?","SHARKS OR TREES",q(0),"q"),("Sharks! About sixty five million years older.",.8,"SHARKS!","BY A LOT",q(1),"r"),("When the first sharks swam, there were no forests to swim past.",.4,"NO FORESTS","BACK THEN",q(1),"h")])
def gauss():
    assert sum(range(1,11))==55 and sum(range(1,101))==5050
    CO=[RED,OG,Y,GN,BL]
    def p(m):
        def d(c,t,u,L):
            for i in range(10):
                x=108+96*i;j=min(i,9-i);on=m and u>j*.45;tx(c,i+1,x,700,84,CO[j] if on else WH)
                if on and i<5: y=760+34*(5-i)+40;c.move_to(x,760);c.line_to(x,y);c.line_to(108+96*(9-i),y);c.line_to(108+96*(9-i),760);c.set_source_rgb(*CO[i]);c.set_line_width(12);c.stroke()
            if m: tx(c,"5 PAIRS × 11 = 55",540,1090,92,Y,pop(u,2.4))
        return d
    return G(("grid","27324F","303D5F"),[("Add every number, from one to ten. Fast!",4.2,"1 TO 10","ADD THEM ALL",p(0),"q"),("Fifty five! Do not add. Make pairs.",2.2,"55!","MAKE PAIRS",p(1),"r"),("Each pair is eleven. For one to one hundred, use fifty pairs of one hundred and one.",.5,"1 TO 100?","5050!",TT(("50 × 101",760,150,WH),("= 5050",980,190,Y)),"h")],(830,1600,.44))
def moonaus():
    def au(c,x,y,k): c.save();c.translate(x,y);c.scale(k,k);c.move_to(-200,-10);c.curve_to(-190,-90,-90,-110,-60,-130);c.curve_to(-30,-190,20,-150,40,-120);c.curve_to(70,-90,80,-190,100,-190);c.curve_to(120,-120,200,-60,200,20);c.curve_to(190,110,130,140,90,130);c.curve_to(40,110,20,60,-50,70);c.curve_to(-110,90,-150,120,-180,90);c.curve_to(-200,60,-205,30,-200,-10);c.close_path();c.set_source_rgb(*hx("D98B3A"));c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(10);c.stroke();c.restore()
    def mo(c,x,y,r): ell(c,x,y,r,r,hx("D5D8DF"),INK,12);[ell(c,x+a*r,y+b*r,q*r,q*r*.9,hx("B4B8C2")) for a,b,q in((-.4,-.3,.2),(.35,.2,.26),(-.1,.5,.14))]
    def d(m):
        def g(c,t,u,L):
            if not m: mo(c,290,820,190);au(c,790,820,1.);tx(c,"THE MOON",290,1080,70);tx(c,"AUSTRALIA",790,1080,70)
            else: p=sm(u/1.);au(c,540+250*(1-p),850,2.05);c.push_group();mo(c,290+250*p,850,348);c.pop_group_to_source();c.paint_with_alpha(.55);tx(c,"4,000 km",540,1240,90,Y,pop(u,1.));tx(c,"3,475 km",540,850,90,WH,pop(u,1.3))
        return g
    return G(("fade","0A0E24","232A55"),[("Which one is wider? The moon, or Australia?",3.2,"WHICH IS WIDER?","MOON OR AUSTRALIA",d(0),"q"),("Australia! By about five hundred kilometres.",1.2,"AUSTRALIA!","REALLY",d(1),"r"),("The moon looks big, because it has no neighbour to compare with.",.4,"NOTHING NEARBY","TO COMPARE",d(0),"")],(540,1640,.4))
def wrongway():
    P_={(i,j):R_.uniform(0,6) for i in range(6) for j in range(7)};o=(2,3)
    def d(c,t,u,L): [arr(c,115+170*i+9*math.sin(t*2.4+w),540+128*j,(math.pi if (i,j)==o else 0)+.12*math.sin(t*2+w),1.05,[Y,hx("FFB3C7"),hx("B9F0C0")][(i+2*j)%3]) for (i,j),w in P_.items()]
    def r(c,t,u,L): d(c,t,u,L);c.set_source_rgba(0,0,0,.62);c.paint();k=pop(u);ell(c,540,880,270*k,270*k,BL,INK,12);arr(c,540,880,math.pi,3.4*k,Y)
    return G(("diag","1F5F8B","256B9B"),[("Everybody go right! Wait. One arrow is going the wrong way!",2.6,"ONE ARROW IS","GOING LEFT",d,"q"),("Hey, you! Turn around!",.7,"WRONG WAY!","GOT HIM",r,"r"),("Colours pull your eyes away. Ignore them, and the shape pops out.",.4,"IGNORE COLOURS","SEE THE SHAPE",d,"")],(540,1640,.4))
def squares5():
    assert 35*35==1225 and 65*65==4225
    def s(a,p): return lambda c,t,u,L:(panel(c,140,500,800,240,CR),tx(c,f"{a}5 × {a}5",540,620,150,Y),tx(c,f"{a} × {a+1}",330,880,110,BL,pop(u,.4)),tx(c,p,330,1060,190,WH,pop(u,1.2)),tx(c,"5 × 5",760,880,110,PK,pop(u,1.8)),tx(c,"25",760,1060,190,WH,pop(u,2.4)))
    return G(("grid","213A33","294840"),[("Thirty five times thirty five, in your head. Easy!",.3,"35 × 35 IN","YOUR HEAD",TT(("35 × 35",850,220,Y)),""),("Take the three. Times the next number, four. Twelve.|Then stick twenty five on the end.",.8,"3 × 4, THEN","ADD 25",s(3,"12"),""),("Your turn. Sixty five times sixty five!",4.,"YOUR TURN!","65 × 65",TT(("65 × 65",820,220,Y),("?",1060,200,RED)),"q"),("Four thousand, two hundred and twenty five!",.8,"4225!","GENIUS",s(6,"42"),"rp"),("It works for every number that ends in five.",.4,"WORKS FOR ALL","ENDING IN 5",s(6,"42"),"h")],(250,1610,.43))
def wagon():
    def wh(c,a):
        ell(c,540,860,350,350,hx("7A4A25"),INK,14);ell(c,540,860,290,290,hx("F1E2C6"))
        for i in range(8): w=a+i*math.pi/4;ln(c,540,860,540+300*math.cos(w),860+300*math.sin(w),hx("7A4A25"),34)
        ell(c,540,860,62,62,hx("5A3519"),INK,12)
    fast=lambda c,t,u,L:wh(c,round(t*30)*math.radians(43))
    slow=lambda c,t,u,L:(wh(c,round(t*30)*math.radians(2.4)),arr(c,540,460,0,1.6,GN))
    return G(("dot","6B4E2E","775836"),[("Which way does this wheel turn? Left, or right?",3.,"WHICH WAY IS IT","TURNING?",fast,"q"),("It really turns right! Watch it slowly.",1.2,"IT TURNS RIGHT!","SLOW MOTION",slow,"r"),("A video is many photos. If the wheel almost makes one full step each photo, it seems to go back.",.5,"VIDEO = PHOTOS","THEY TRICK YOU",fast,"")],(540,1610,.42))
def jumble():
    S_=["YUOR BRIAN","CAN RAED","TIHS EASLIY"];F_=["YOUR BRAIN","CAN READ","THIS EASILY"];assert all(sorted(a)==sorted(b) for a,b in zip(S_,F_))
    def d(m):
        def g(c,t,u,L):
            panel(c,60,520,960,600,DK)
            for i,(a,b) in enumerate(zip(S_,F_)): tx(c,b if m and u>.3+i*.4 else a,540,630+185*i,124,GN if m and u>.3+i*.4 else WH)
        return g
    def e(c,t,u,L):
        panel(c,60,620,960,400,DK);x=250
        for i,z in enumerate("BRIAN"): tx(c,z,x+i*145,820,190,Y if i in(0,4) else GY)
    return G(("wave","3F6D4E","487A58"),[("Can you read this? The letters are all mixed up!",3.4,"CAN YOU","READ THIS?",d(0),"q"),("You did it! Without any effort.",.9,"YOU DID IT!","EASY?",d(1),"rp"),("The first and last letters are correct. Your brain guesses the middle.",.5,"FIRST + LAST","ARE ENOUGH",e,"h")],(540,1570,.5))
def guards():
    def dr(c,x,col,o=0): c.rectangle(x-130,520,260,430);c.set_source_rgb(*col);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(13);c.stroke();ell(c,x+90,740,16,16,Y,INK,6);bn(c,x,740,1.2) if o else None
    def d(m):
        def g(c,t,u,L):
            dr(c,290,BL);dr(c,790,RED);hd(c,290,1110,.42,cap=hx("33333D"));hd(c,790,1110,.42,cap=hx("33333D"))
            if m==0: tx(c,"TRUTH?",290,1290,64);tx(c,"LIAR?",790,1290,64)
            if m==1: tx(c,"WHAT WOULD HE SAY?",540,1290,72,Y,pop(u,.2))
        return g
    return G(("fade","4A2B52","2A1732"),[("Two doors. One is safe. One guard always lies, one always tells the truth.",.4,"ONE GUARD LIES","ONE IS HONEST",d(0),""),("You get one question. What do you ask?",4.,"ONLY ONE","QUESTION",d(0),"q"),("Ask any guard: which door would the other one call safe?",.8,"ASK ABOUT","THE OTHER GUARD",d(1),"r"),("Both will point to the wrong door! So walk through the other one.",.5,"NOW PICK THE","OPPOSITE DOOR",d(1),"h")],(540,1690,.34))
def ice():
    def g_(c,t,u,m):
        x,y,w,h=540,1220,460,640;p=0 if m==0 else sm(u/1.6) if m==1 else 1;glass(c,x,y,w,h,.985);k=1-p
        if k>.03:
            for a,b in((-100,0),(90,10)): c.save();c.translate(x+a,y-h+20+b+5*math.sin(t*3+a));c.rotate(.12*math.sin(t*2+a));rr(c,-80*k,-60*k,160*k,150*k,20*k+1);c.set_source_rgba(.88,.97,1,.95);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(9);c.stroke();c.restore()
    return G(("diag","2B6A8C","32779C"),[("This glass is full to the top. What happens when the ice melts?",3.4,"ICE MELTS.","DOES IT SPILL?",lambda c,t,u,L:g_(c,t,u,0),"q"),("Not one drop!",1.7,"NOT ONE DROP!","SAME LEVEL",lambda c,t,u,L:g_(c,t,u,1),"r"),("Floating ice already pushes away exactly as much water as it will become.",.4,"ICE ALREADY MADE","ITS OWN SPACE",lambda c,t,u,L:g_(c,t,u,2),"h")],(180,1650,.36))
def egg():
    def e_(c,x,y,a,k=1,f=hx("FBE9D0")): c.save();c.translate(x,y);c.rotate(a);c.scale(k,k);c.move_to(0,-130);c.curve_to(80,-130,115,0,115,40);c.curve_to(115,110,60,140,0,140);c.curve_to(-60,140,-115,110,-115,40);c.curve_to(-115,0,-80,-130,0,-130);c.close_path();c.set_source_rgb(*f);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(12);c.stroke();ell(c,-35,-40,16,24,WH);c.restore()
    def d(m):
        def g(c,t,u,L):
            e_(c,290,820,0 if not m else u*13);e_(c,790,820,0 if not m else 2.2*math.sin(min(u,2.4)*1.7)*max(.25,1-u/4))
            if m: tx(c,"BOILED",290,1060,84,GN,pop(u,.4));tx(c,"RAW",790,1060,84,RED,pop(u,.8))
            else: tx(c,"A",290,1060,110);tx(c,"B",790,1060,110)
        return g
    return G(("dot","C98A2B","D59839"),[("One egg is boiled, one is raw. How can you tell, without breaking them?",3.6,"BOILED OR RAW?","DON'T BREAK IT",d(0),"q"),("Spin them! The boiled egg spins fast.",1.4,"SPIN THEM!","A IS BOILED",d(1),"rp"),("Inside a raw egg the liquid moves about, and slows the spin.",.5,"LIQUID INSIDE","SLOWS IT DOWN",d(1),"h")],(540,1570,.5))
def coins():
    def co(c,x,y,a,f): ell(c,x,y,150,150,f,INK,12);ring(c,x,y,122,INK,5);c.save();c.translate(x,y);c.rotate(a);arr(c,0,0,-math.pi/2,1.5,WH);c.restore()
    def d(m):
        def g(c,t,u,L):
            p=0 if m==0 else min(1,u/3.6) if m==1 else 1;a=-math.pi/2+2*math.pi*p;co(c,540,930,0,hx("C0C4CC"));co(c,540+300*math.cos(a),930+300*math.sin(a),4*math.pi*p,Y)
            if m: tx(c,f"{2*p:.1f} TURNS",540,1475,96,Y)
        return g
    return G(("ray","3A5A40","436649"),[("The gold coin rolls once around the silver coin. Same size!|How many times does it spin?",3.,"HOW MANY TIMES","WILL IT SPIN?",d(0),"q"),("Watch the arrow. Two times!",2.6,"COUNT WITH ME","",d(1),"r"),("One spin for rolling, and one more, for going around the circle.",.4,"TWO SPINS!","NOT ONE",d(2),"h")],(180,1700,.3))
def map4():
    A=[-math.pi/2+i*2*math.pi/5 for i in range(6)];CO=[Y,RED,BL,RED,BL,GN]
    assert all(CO[1+i]!=CO[1+(i+1)%5] and CO[1+i]!=CO[0] for i in range(5))
    def d(m):
        def g(c,t,u,L):
            for i in range(5):
                c.new_path();c.arc(540,860,370,A[i],A[i+1]);c.arc_negative(540,860,150,A[i+1],A[i]);c.close_path();c.set_source_rgb(*(CO[i+1] if m==2 or (m==1 and u>.4+i*.4) else CR));c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(14);c.stroke()
            ell(c,540,860,150,150,Y if m else CR,INK,14)
        return g
    return G(("wave","35516B","3D5D7A"),[("Colour this map. Neighbours must have different colours.|What is the fewest you need?",3.,"FEWEST COLOURS?","NO TWINS TOUCH",d(0),"q"),("Four!",2.6,"FOUR!","WATCH",d(1),"r"),("And here is the wow. No flat map in the world ever needs more than four.",.4,"EVERY MAP EVER","4 IS ENOUGH",d(2),"h")])
def percent():
    assert .16*25==4 and .25*16==4
    return G(("grid","5A2E57","693768"),[("What is sixteen percent of twenty five? Hard?",3.6,"16% OF 25","= ?",TT(("16% OF 25",840,170,Y)),"q"),("Swap them! Twenty five percent of sixteen. Four!",1.2,"SWAP THEM!","IT'S 4",TT(("16% OF 25",620,120,WH),("=",770,120,Y),("25% OF 16",920,150,GN),("= 4",1110,190,Y),gap=.5),"r"),("Percent just means multiply, and multiplying works both ways.",.4,"IT ALWAYS","WORKS BOTH WAYS",TT(("8% OF 50 = 4",720,120,WH),("50% OF 8 = 4",920,120,GN),gap=.6),"h")],(830,1600,.45))
def story():
    I=["k","g","h","s","b","n"];N=["MONKEY","GIFT","HEART","STAR","BANANA","MOON"]
    def l(m): return lambda c,t,u,L:[(panel(c,80+320*(i%3),500+360*(i//3),290,320,CR),item(c,k,225+320*(i%3),640+360*(i//3),1.35) if m==0 or (m==2 and u>.3+i*.35) else tx(c,"?",225+320*(i%3),650+360*(i//3),170,RED),tx(c,i+1,115+320*(i%3),535+360*(i//3),50)) for i,k in enumerate(I)]
    def s(c,t,u,L):
        i=min(5,int(u/L*6.6));[item(c,I[j],540+(j-i)*330,860-(60*abs(math.sin(t*5)) if j==i else 0),2.2 if j==i else 1.2) for j in range(max(0,i-1),min(6,i+2))];tx(c,N[i],540,1120,120,Y)
    return G(("dot","2F4B7C","37568C"),[("Six things, in order. Do not learn them. Make a story!",.6,"6 THINGS","IN ORDER",l(0),""),("The monkey opens a gift. Inside is a heart. It flies to a star, eats a banana, and sleeps on the moon.",.4,"MAKE A STORY","SEE IT HAPPEN",s,""),("Now say all six, in order!",5.,"YOUR TURN!","SAY ALL 6",l(1),"q"),("Got them? Brains forget lists, but they love stories.",1.6,"BRAINS LOVE","STORIES",l(2),"rp")],(540,1650,.38))
def walker():
    r=random.Random(5)
    def J(t):
        p=2*math.pi*t/1.15;H=(0,0);S=(12,-250);o=[(20,-350),S,H]
        for s in(0,math.pi):
            a=.48*math.sin(p+s);k=.75*max(0,math.sin(p+s+1.2));kn=(165*math.sin(a),165*math.cos(a));an=(kn[0]+165*math.sin(a-k),kn[1]+165*math.cos(a-k));b=-.5*math.sin(p+s);el=(S[0]+115*math.sin(b),S[1]+115*math.cos(b));wr=(el[0]+110*math.sin(b+.35),el[1]+110*math.cos(b+.35));o+=[kn,an,el,wr]
        return o
    N0=[(r.uniform(-300,300),r.uniform(-330,330)) for _ in range(11)]
    def d(m):
        def g(c,t,u,L):
            c.rectangle(0,440,1080,860);c.set_source_rgb(*hx("0B0B12"));c.fill();P=J(t);b=6*abs(math.sin(2*math.pi*t/1.15))
            if m==2: [ln(c,540+P[i][0],850+P[i][1]-b,540+P[j][0],850+P[j][1]-b,GY,10) for i,j in((0,1),(1,2),(2,3),(3,4),(1,5),(5,6),(2,7),(7,8),(1,9),(9,10))]
            for i,(x,y) in enumerate(N0 if m==0 else P): ell(c,540+x,850+y-(b if m else 0),17,17,WH)
        return g
    return G(("fade","2B2B3A","14141C"),[("Eleven dots. What do you see? Nothing, right?",1.6,"JUST 11 DOTS?","",d(0),"q"),("Now I make them move.",1.8,"NOW LOOK!","WHO IS IT?",d(1),"r"),("A person walking! There is no face, no body, only dots.",.7,"A PERSON","WALKING!",d(2),""),("Your brain knows how people move. It needs very little to see one.",.4,"YOUR BRAIN","KNOWS THE WALK",d(1),"h")],(540,1610,.42))
def volume():
    assert 1*1*4==2*2*1
    def d(m):
        def g(c,t,u,L):
            p=sm(u/1.8) if m==1 else float(m>1);glass(c,280,1200,200,640,.94*(1-p) if m else .94,OG);glass(c,760,1200,400,240,.0 if 0 else (.63 if m==0 else 0) ,OG) if m==0 else glass(c,760,1200,400,240,.63*p,GN)
            if m==0: tx(c,"A",280,480,90);tx(c,"B",760,880,90)
            if m: ln(c,540,1200-151,980,1200-151,RED,8);tx(c,"SAME!",760,880,110,Y,pop(u,1.6) if m==1 else 1)
        return g
    assert abs(200*200*640*.94-400*400*240*.63)/(200*200*640*.94)<.01
    return G(("diag","2D5B52","346960"),[("Two square glasses of juice. Which one has more? A, or B?",3.2,"WHICH HAS","MORE JUICE?",d(0),"q"),("Pour A into B's glass. It is the same!",1.6,"POUR IT...","SAME AMOUNT!",d(1),"r"),("We look at height, and forget the width. Twice as wide means four times the space.",.4,"TWICE AS WIDE =","4 TIMES THE SPACE",d(2),"")],(540,1640,.4))
def towel():
    def tw(c,t,u,L): c.save();c.translate(540,830);c.rotate(.05*math.sin(t*3));rr(c,-190,-260,380,520,24);c.set_source_rgb(*PK);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(13);c.stroke();[(c.rectangle(-185,y,370,34),c.set_source_rgb(*WH),c.fill()) for y in(-180,150)];c.restore();[drop(c,540+x,1130+60*((u*1.3+i*.3)%1),.5) for i,x in enumerate((-120,10,130))]
    q=lambda c,t,u,L:(tx(c,"?",540,860,520,Y,1+.04*math.sin(t*6)),[drop(c,x,560+500*((t*.5+i*.27)%1),.7) for i,x in enumerate((150,300,790,930))])
    return G(("ray","2A7F86","318D95"),[("A riddle! What gets wetter, the more it dries?",4.6,"GETS WETTER THE","MORE IT DRIES",q,"q"),("A towel! It dries you, and gets wet itself.",.9,"A TOWEL!","OF COURSE",tw,"rp"),("Dries has two meanings. The best riddles hide in one little word.",.4,"ONE WORD","TWO MEANINGS",tw,"h")],(250,1610,.45))
def sky():
    W_=[(RED,.15),(OG,.12),(Y,.1),(GN,.07),(BL,.045)]
    def d(m):
        def g(c,t,u,L):
            c.rectangle(0,440,1080,860);c.set_source_rgb(*hx("7CC4F2" if not m else "DDF1FF"));c.fill();sun(c,130,560,80,t)
            if m:
                r=random.Random(3);D_=[(r.uniform(420,980),r.uniform(520,1240)) for _ in range(16)]
                for x,y in D_: ell(c,x,y,10,10,GY)
                ph=t*3
                for x0,x1 in((260,1060),):
                    c.move_to(x0,600)
                    for i in range(81): c.line_to(x0+i*10,600+34*math.sin(i*.16-ph))
                    c.set_source_rgb(*RED);c.set_line_width(13);c.stroke()
                c.move_to(260,760);[c.line_to(260+i*10,760+i*1.6+26*math.sin(i*.5-ph*2)) for i in range(35)];c.set_source_rgb(*BL);c.set_line_width(13);c.stroke()
                for k in range(7):
                    a=k*.9+.3;x,y=620,820;c.move_to(x,y)
                    for i in range(1,30): q=i*9*min(1,u/1.);c.line_to(x+q*math.cos(a)-14*math.sin(i*.9-ph*2)*math.sin(a),y+q*math.sin(a)+14*math.sin(i*.9-ph*2)*math.cos(a))
                    c.set_source_rgb(*BL);c.set_line_width(10);c.stroke()
        return g
    return G(("fade","2F6FB0","7FB8E6"),[("Sunlight is white. So why is the sky blue?",3.6,"WHY IS THE SKY","BLUE?",d(0),"q"),("Because white light hides all the colours.|Air bounces blue light everywhere. Red mostly goes straight.",.6,"AIR SCATTERS","BLUE LIGHT",d(1),"r"),("So wherever you look up, blue light reaches your eyes.",.4,"BLUE COMES FROM","EVERYWHERE",d(0),"h")],(540,1610,.42))
def giraffe():
    def gi(c,x,m,u):
        c.rectangle(x-48,620,96,520);c.set_source_rgb(*hx("F2C45A"));c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(12);c.stroke();[ell(c,x+a,b,17,22,hx("A8682A")) for a,b in((-20,700),(18,780),(-16,870),(20,960),(-14,1050))] if not m else None;ell(c,x+20,580,105,68,hx("F2C45A"),INK,12);ell(c,x+40,565,12,14,INK);[ln(c,x+a,520,x+a,475,hx("A8682A"),16) for a in(-10,30)]
        if m: [(rr(c,x-34,632+72*i,68,60,14),c.set_source_rgb(*WH),c.fill_preserve(),c.set_source_rgb(*INK),c.set_line_width(8),c.stroke()) for i in range(7) if u>.3+i*.2]
    def hu(c,x,m,u):
        c.rectangle(x-48,960,96,180);c.set_source_rgb(*SKN);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(12);c.stroke();ell(c,x,830,130,140,SKN,INK,12);[ell(c,x+s*45,815,12,15,INK) for s in(-1,1)];c.move_to(x-40,890);c.curve_to(x-20,915,x+20,915,x+40,890);c.set_source_rgb(*INK);c.set_line_width(10);c.stroke()
        if m: [(rr(c,x-34,966+24.5*i,68,19,7),c.set_source_rgb(*WH),c.fill_preserve(),c.set_source_rgb(*INK),c.set_line_width(5),c.stroke()) for i in range(7) if u>.3+i*.2]
    d=lambda m:lambda c,t,u,L:(gi(c,300,m,u if m<2 else 9),hu(c,780,m,u if m<2 else 9),tx(c,"7",300,1240,110,Y,pop(u,1.6)) if m else 0,tx(c,"7",780,1240,110,Y,pop(u,1.6)) if m else 0)
    return G(("wave","4C8C5A","569A66"),[("Who has more neck bones? A giraffe, or you?",3.2,"MORE NECK BONES?","GIRAFFE OR YOU",d(0),"q"),("Same number! Seven, and seven.",1.4,"BOTH HAVE 7!","SAME AS YOU",d(1),"r"),("Almost every mammal has seven. The giraffe just has giant ones.",.4,"SAME NUMBER","JUST GIANT ONES",d(2),"h")],(540,1640,.4))
def fraser():
    def d(m):
        def g(c,t,u,L):
            c.rectangle(50,450,980,860);c.set_source_rgb(*hx("8E9AA8"));c.fill()
            for j,R in enumerate((110,185,260,335,410)):
                n=int(R/7.4)
                for i in range(n):
                    a=i*2*math.pi/n;x,y=540+R*math.cos(a),880+R*math.sin(a);c.save();c.translate(x,y);c.rotate(a+math.pi/2+.36);c.rectangle(-21,-10,42,20);c.set_source_rgb(*((1,1,1) if i%2 else (0,0,0)));c.fill();c.restore()
            if m: k=min(5,int(u/.35)+1) if m==1 else 5;[ring(c,540,880,R,[RED,Y,GN,PK,BL][j],12) for j,R in enumerate((110,185,260,335,410)[:k])]
        return g
    return G(("diag","5B3A3A","694444"),[("Is this a spiral? Follow it with your finger!",3.6,"IS THIS","A SPIRAL?",d(0),"q"),("No spiral! Five separate circles.",1.8,"5 CIRCLES!","NO SPIRAL",d(1),"r"),("Every little block is tilted. Your brain joins the tilts, and sees a spiral.",.4,"TILTED BLOCKS","TRICK YOU",d(0),"")],(540,1620,.41))
def honey():
    def hexs(c,k,f):
        r=86*k
        for j in range(5):
            for i in range(6): x=110+i*r*1.732+(j%2)*r*.866;y=560+j*r*1.5;poly(c,[(x+r*math.cos(math.pi/6+q*math.pi/3),y+r*math.sin(math.pi/6+q*math.pi/3)) for q in range(6)],f,10)
    def circ(c):
        for j in range(5):
            for i in range(6): ell(c,120+i*160+(j%2)*0,580+j*150,75,75,Y,INK,10)
    def clip(f): return lambda c,t,u,L:(c.save(),rr(c,60,470,960,790,36),c.clip(),c.set_source_rgb(*hx("6B4A1E")),c.paint(),f(c,t,u,L),c.restore(),rr(c,60,470,960,790,36),c.set_source_rgb(*INK),c.set_line_width(12),c.stroke())
    return G(("dot","8C6416","9A7020"),[("Bees build with six sided rooms. Why not circles?",3.6,"WHY DO BEES","BUILD HEXAGONS?",clip(lambda c,t,u,L:hexs(c,1,Y)),"q"),("Look! Circles leave holes between them. Wasted space!",.9,"CIRCLES","LEAVE GAPS",clip(lambda c,t,u,L:circ(c)),"r"),("Hexagons fit perfectly, and use the least wax to hold the most honey.",.4,"NO GAPS","LEAST WAX",clip(lambda c,t,u,L:hexs(c,1,OG)),"h")])
def leap():
    import calendar as cal;assert not cal.isleap(1900) and cal.isleap(2000) and cal.isleap(2028) and not cal.isleap(2027)
    return G(("grid","3C3F6B","474B7C"),[("Every four years is a leap year. So, was nineteen hundred a leap year?",3.4,"WAS 1900 A","LEAP YEAR?",TT(("1900",860,340,Y)),"q"),("No! Surprised?",.9,"NO!","NOT THAT ONE",O(["1900  NO","2000  YES","2028  YES"]),"r"),("Century years only count, if you can divide them by four hundred.",.5,"÷ 4  YES","÷ 100 NEEDS ÷ 400",O(["1900 ÷ 400  NO","2000 ÷ 400  YES"],1),""),("It keeps our calendar in step with the sun.",.4,"IT KEEPS US IN","STEP WITH THE SUN",lambda c,t,u,L:(sun(c,540,860,150,t),earth(c,540+370*math.cos(t),860+300*math.sin(t),60)),"h")],(830,1610,.43))
def digits_():
    S_=[("4",2),("1",3),("3",1),("2",4),("5",3),("1",4)];n=len(S_)
    def q(c,t,u,L): i=min(n-1,int(u/L*n));a,k=S_[i];panel(c,80,640,920,420,DK);[tx(c,a,540+(j-(k-1)/2)*200,850,280,WH) for j in range(k)];tx(c,f"{i+1} / {n}",540,1150,70,Y)
    def a(c,t,u,L): [ (tx(c," ".join(a for _ in range(k)),330,540+i*125,92,WH),tx(c,f"= {k}",800,540+i*125,92,Y,pop(u,i*.15))) for i,(a,k) in enumerate(S_)]
    return G(("ray","7A3E1D","884825"),[("Do not read the number. Say how many there are!",.2,"HOW MANY DIGITS?","DON'T READ THEM",lambda c,t,u,L:(panel(c,80,640,920,420,DK),[tx(c,"4",440+200*j,850,280,WH) for j in range(2)],tx(c,"SAY: TWO",540,1150,90,GN)),""),("Go! Go! Go!",6.6,"HOW MANY?","OUT LOUD!",q,"q"),("Did you slip? Here are the answers.",1.4,"HOW DID","YOU DO?",a,"r"),("Reading is automatic. Your brain reads first, and counts second.",.4,"READING WINS","COUNTING WAITS",a,"h")],(540,1600,.45))
def sunflower():
    F=[1,1,2,3,5,8,13];assert all(F[i]==F[i-1]+F[i-2] for i in range(2,7))
    def s(c,t,u,L):
        n=int(min(1,u/2.6)*380)
        for i in range(n): r=19*math.sqrt(i);a=i*math.radians(137.508);ell(c,540+r*math.cos(a),890+r*math.sin(a),7+i*.012,7+i*.012,[hx("FFD23A"),hx("FFB52E"),hx("E88A1A")][i%3])
    row=lambda m:lambda c,t,u,L:[(panel(c,40+145*i,760,130,190,Y if i==6 else CR),tx(c,z if i<6 or m else "?",105+145*i,855,86,WH if i<6 else (GN if m else RED))) for i,z in enumerate(F)]
    return G(("fade","20402B","0F2116"),[("One, one, two, three, five, eight. What comes next?",4.,"WHAT COMES","NEXT?",row(0),"q"),("Thirteen! Add the last two, every time.",.8,"13!","5 + 8",row(1),"rp"),("And nature loves these numbers. Count the spirals in a sunflower!",2.6,"LOOK CLOSER","A SUNFLOWER",s,""),("Growing this way packs the seeds tightly, with no big gaps.",.4,"IT PACKS SEEDS","PERFECTLY",lambda c,t,u,L:s(c,t,9,L),"h")])
def birthday():
    q=1.
    for i in range(23): q*=(365-i)/365
    assert .5<1-q<.51
    def d(m): return lambda c,t,u,L:[hd(c,150+195*(i%5),530+165*(i//5),.22,cap=(RED if m and i in(7,18) else None),look=math.sin(t*2+i)) for i in range(23)]
    return G(("wave","6A3B7E","77478C"),[("Twenty three monkeys at a party. What is the chance that two share a birthday?",3.4,"23 AT A PARTY","SAME BIRTHDAY?",d(0),"q"),("Fifty percent! One in two!",1.,"50%!","NOT A TYPO",d(1),"rp"),("Because you compare every pair. And twenty three friends make two hundred and fifty three pairs.",.4,"IT'S ABOUT PAIRS","253 PAIRS",d(1),"h")],(540,1650,.38))
def bolthot():
    def d(m):
        def g(c,t,u,L):
            c.new_path();P=[(330,470),(210,790),(310,770),(250,1120),(470,700),(360,720),(430,470)];poly(c,P,Y,13);sun(c,790,800,130,t);tx(c,"LIGHTNING",310,1190,70);tx(c,"SUN'S SURFACE",790,1060,58)
            if m: tx(c,"30,000 °C",320,1280,80,Y,pop(u,.3));tx(c,"5,500 °C",790,1150,80,WH,pop(u,.8))
        return g
    return G(("fade","1A1B3A","3B2A55"),[("Which is hotter? A bolt of lightning, or the surface of the sun?",3.2,"WHICH IS","HOTTER?",d(0),"q"),("Lightning! About five times hotter.",1.2,"LIGHTNING!","5 TIMES HOTTER",d(1),"r"),("It heats the air so fast that the air explodes. That bang is thunder!",.4,"HOT AIR EXPLODES","= THUNDER",d(1),"h")],(540,1660,.37))
def rope():
    assert round(100/(2*math.pi))==16
    def d(m):
        def g(c,t,u,L): gp=0 if m==0 else 46*sm(u/1.2);earth(c,540,870,290);ring(c,540,870,304+gp,Y,14);(tx(c,"16 cm",540,1310,110,Y,pop(u,.8)),item(c,"k",540,540 if 0 else 1180,.0001)) if m else tx(c,"+ 1 m",540,1260,100,WH)
        return g
    return G(("dot","123A52","174660"),[("A rope goes tight around the whole Earth. I add just one metre.",.3,"A ROPE AROUND","THE EARTH",d(0),""),("If it lifts evenly, how big is the gap? Can a cat fit under?",3.4,"ADD 1 METRE","HOW BIG A GAP?",lambda c,t,u,L:(d(0)(c,t,u,L)),"q"),("Sixteen centimetres! All the way around!",1.,"16 cm!","EVERYWHERE",d(1),"r"),("The size of the ball does not matter. It is the same for a football!",.5,"SAME FOR","A FOOTBALL",lambda c,t,u,L:(ball_(c,540,870,150,WH),ring(c,540,870,235,Y,14),tx(c,"16 cm",540,560,100,Y)),"h")],(180,1660,.36))
def river():
    ST=[("TMB",""),("TB","M"),("TB","M"),("B","TM"),("MB","T"),("M","TB"),("M","TB"),("","TMB")]
    X=dict(T=0,M=1,B=2);mv=["M","","T","M","B","","M"]
    def who(c,k,x,y,z=1): cat(c,x,y,.42*z) if k=="T" else hd(c,x,y,.36*z) if k=="M" else bn(c,x,y,1.1*z)
    def base(c): c.rectangle(0,440,1080,860);c.set_source_rgb(*hx("5DB35F"));c.fill();c.rectangle(0,700,1080,340);c.set_source_rgb(*hx("3E9BDC"));c.fill()
    def q(c,t,u,L): base(c);[who(c,k,240+300*i,1170) for i,k in enumerate("TMB")];boat(c,540,980)
    def boat(c,x,y): poly(c,[(x-150,y-20),(x+150,y-20),(x+100,y+60),(x-100,y+60)],hx("9A5B2B"),12)
    def r(c,t,u,L):
        T0=(L-.4)/7;i=min(6,int(u/T0));p=sm((u-i*T0)/(T0*.85)) if u<7*T0 else 1;base(c);dn=i%2==0;pos={k:0 for k in"TMB"}
        for j in range(i):
            if mv[j]: pos[mv[j]]^=1
        y=980-(230*p if dn else 230*(1-p));boat(c,540,y);tx(c,f"TRIP {i+1}",900,870,70,Y)
        for k in"TMB": who(c,k,540,y-60,.9) if k==mv[i] else who(c,k,240+300*X[k],1170 if not pos[k] else 560)
    chk=[set("TMB"),set()];
    for j,m_ in enumerate(mv):
        a,b=(0,1) if j%2==0 else (1,0)
        if m_: chk[a].discard(m_);chk[b].add(m_)
        left=chk[a];assert not({"T","M"}<=left) and not({"M","B"}<=left),(j,left)
    assert chk[1]==set("TMB")
    return G(("wave","2F6B45","367850"),[("My boat takes me, and one more. Alone, the tiger eats the monkey, and the monkey eats the banana!",.3,"CROSS THE RIVER","ONE AT A TIME",q,""),("How do I get all three across?",3.4,"HOW DO THEY","ALL CROSS?",q,"q"),("Monkey first. Go back. Take the tiger, but bring the monkey back!|Then the banana. Go back. Monkey last. Seven trips!",.6,"7 TRIPS","WATCH",r,"r"),("The secret is taking a step back. Sometimes, that is the way forward.",.4,"GO BACK TO","MOVE FORWARD",lambda c,t,u,L:(base(c),[who(c,k,240+300*i,560) for i,k in enumerate("TMB")]),"p")],(540,1680,.35))
NAMES=[sharks,wrongway,squares5,wagon,towel,moonaus,fraser,story,coins,egg,walker,percent,giraffe,jumble,ice,map4,gauss,sky,guards,honey,volume,birthday,digits_,bolthot,sunflower,rope,leap,river]
def upside():
    def face(c,x,y,k,r,m):
        c.save();c.translate(x,y);c.rotate(r);c.scale(k,k);ell(c,0,0,230,270,SKN,INK,14);c.move_to(-215,-90);c.curve_to(-190,-330,190,-330,215,-90);c.curve_to(100,-190,-100,-190,-215,-90);c.set_source_rgb(*DK);c.fill_preserve();c.set_source_rgb(*INK);c.stroke()
        for s in(-1,1): c.save();c.translate(s*88,-30);c.scale(1,-1 if m else 1);ell(c,0,0,46,30,WH,INK,8);ell(c,0,2,18,18,INK);ln(c,-48,-52,48,-60 if s>0 else -44,INK,14);c.restore()
        ln(c,0,0,-14,60,INK,10);ln(c,-14,60,14,64,INK,10);c.save();c.translate(0,140);c.scale(1,-1 if m else 1);c.move_to(-85,-22);c.curve_to(-40,46,40,46,85,-22);c.close_path();c.set_source_rgb(*RED);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(10);c.stroke();c.restore();c.restore()
    return G(("diag","356A7A","3D7788"),[("Two faces, upside down. Do they both look normal?",3.2,"ANYTHING","STRANGE?",lambda c,t,u,L:(face(c,290,860,.85,math.pi,0),face(c,790,860,.85,math.pi,1)),"q"),("Now I turn them around. Yikes!",1.8,"TURN THEM...","YIKES!",lambda c,t,u,L:(lambda a:(face(c,290,860,.85,a,0),face(c,790,860,.85,a,1)))(math.pi*(1-sm((u-.5)/1.1))),"r"),("Your brain is an expert on faces, but only the right way up.",.4,"FACE EXPERT","ONLY RIGHT WAY UP",lambda c,t,u,L:(face(c,290,860,.85,0,0),face(c,790,860,.85,0,1)),"h")],(540,1620,.42))
def threecups():
    def cu(c,x,y,up,col=RED): c.save();c.translate(x,y);c.scale(1,1 if up else -1);poly(c,[(-105,-130),(105,-130),(75,130),(-75,130)],col,13);c.rectangle(-108,-134,216,34);c.set_source_rgb(*WH);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(10);c.stroke();c.restore()
    X=[210,540,870];S0=[1,0,1]
    def d(S,lab=None): return lambda c,t,u,L:([cu(c,X[i],850,S[i]) for i in range(3)],tx(c,lab,540,1100,80,Y) if lab else 0)
    def mv(a,b): return a
    S1=[1,1,0]
    def par(c,t,u,L): [cu(c,X[i],850-(60*math.sin(math.pi*((u*1.2)%1)) if i in((0,1),(1,2),(0,2))[int(u*1.2)%3] else 0),[1,0,0][i] if 0 else S0[i]) for i in range(3)]
    # turning two at a time never changes whether the number of cups that are down is odd
    seen={(1,0,1)};fr_={(1,0,1)}
    while fr_:
        n=set()
        for s in fr_:
            for a,b in((0,1),(1,2),(0,2)): z=list(s);z[a]^=1;z[b]^=1;n.add(tuple(z))
        fr_=n-seen;seen|=n
    assert (1,1,1) not in seen
    return G(("ray","7B2D4B","8A3757"),[("Turn two cups at a time. Can you make all three face up?",.4,"TURN 2 AT A TIME","ALL 3 UP?",d(S0,"1 IS UPSIDE DOWN"),""),("Think! How many moves?",3.6,"HOW MANY","MOVES?",par,"q"),("Trick question. It is impossible!",.8,"IMPOSSIBLE!","SORRY",d(S0),"r"),("One cup is down. Two flips keep that number odd, forever. So it can never be zero.",.5,"1 DOWN = ODD","NEVER REACHES 0",d(S0,"ODD STAYS ODD"),"h")],(540,1600,.46))
NAMES=NAMES[:10]+[upside]+NAMES[10:20]+[threecups]+NAMES[20:]
assert len(NAMES)==30
reg(NAMES,"sat")
if __name__=="__main__": main(dict(ALL=K.ALL),"sat")
