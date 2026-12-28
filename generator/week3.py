"fourteen different games for Tue 29 and Wed 30 Dec. python3 week3.py sheet out.png [names] | week3.py <name> out.mp4"
import week2 as K
from week2 import *
def B2(a,b): return bg(a,b)
def bn(c,x,y,k=1.,r=0): c.save();c.translate(x,y);c.scale(k,k);banana(c,0,4,r);c.restore()
def reveal(t,h): return max(.001,back((t-h)/.3)) if t>h else .001
def paint(c,B): c.set_source_surface(B);c.paint()
def crescent(c,x,y,k,r,f):
    c.save();c.translate(x,y);c.rotate(r);c.scale(k,k);c.new_path();c.arc(0,0,80,.62,2*math.pi-.62);c.arc_negative(48,0,52,2*math.pi-1.15,1.15);c.close_path();c.set_source_rgb(*f);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(9);c.set_line_join(C.LINE_JOIN_ROUND);c.stroke();c.restore()
LR=("LEFT","RIGHT")
# T1 hidden banana among moons
def moons():
    v=Track();v.say("One of these moons is a banana. I need it!",.15);v.say("Quick, before I get hungry!");h=9.2;v.say("There! Banana moon!",at=h+.15);v.say("How many seconds did you need?");D=v.end()+.4
    r=random.Random(21);nx,ny=7,7;odd=(4,4);P_={(i,j):(75+155*i+r.uniform(-12,12),540+140*j+r.uniform(-12,12),r.uniform(0,6.28)) for i in range(nx) for j in range(ny)};B=B2("1B2350","232C62")
    def f(c,t,e):
        paint(c,B);q=t-h
        for z,(x,y,a) in P_.items():
            w=a+.25*math.sin(t*2+x)
            if z==odd: bn(c,x,y,.72,w)
            else: crescent(c,x,y,.66,w,hx("FFE14D"))
        if t<h: bar(c,t,h);title(c,"49 MOONS?","ONE IS A BANANA!",1,punch(t)) if t<h-3 else title(c,"FOUND IT?",str(3-int(min(2.99,t-h+3))))
        else:
            c.set_source_rgba(0,0,0,.62*sm(q/.2));c.paint();x,y,a=P_[odd];z=reveal(t,h);ell(c,x,y,190*z,190*z,hx("3A8DFF"),Y,14);bn(c,x,y,1.6*z,.2*math.sin(t*9));title(c,"THERE IT IS!","NOT A MOON",z)
        mon(c,"happy" if q>.4 else "watch",0,540,1650,.36,t,e)
    return D,f,v,[h-3,h-2,h-1],h,()
# T2 hidden square
def corners():
    v=Track();v.say("Is this blue shape growing, and shrinking?",.2);v.wait(2.2);T=v.now;v.say("Let me open the curtains.");t2=v.now;v.say("It is just a square, spinning! It never changed size.");v.say("Did your brain fall for it?");D=v.end()+.4;B=B2("7A2E3B","873746")
    def f(c,t,e):
        paint(c,B);panel(c,60,480,960,720,hx("FFF4DF"));c.save();rr(c,65,485,950,710,32);c.clip();p=sm((t-T-.4)/.9);c.save();c.translate(540,840);c.rotate(t*1.15);s=205;c.rectangle(-s,-s,2*s,2*s);c.restore();c.set_source_rgb(*hx("2F6BFF"));c.fill()
        o=330*p;g=62
        for sx in(-1,1):
            for sy in(-1,1):
                x=540+sx*(g+230+o) ;y=840+sy*(g+130+o*.8);c.rectangle(x-230,y-150,460,300);c.set_source_rgba(*hx("F2A33A"),1);c.fill()
        c.restore();rr(c,60,480,960,720,36);c.set_source_rgb(*INK);c.set_line_width(10);c.stroke()
        if t<T: bar(c,t,T);title(c,"GROWING OR","SHRINKING?",1,punch(t))
        elif t<t2: title(c,"WATCH...","")
        else: title(c,"JUST SPINNING!","SAME SIZE",reveal(t,t2))
        mon(c,"shock" if t2<t<t2+.8 else "watch",math.sin(t*2),540,1475,.56,t,e)
    return D,f,v,[],t2,((T+.4,"swish",.9),)
# T3 count falling bananas
def rain():
    v=Track();v.say("Count the bananas. Only the bananas!",.1);r=random.Random(8);n=9;items=[];t0=v.now+.1
    kinds=["b"]*n+["a"]*8+["o"]*6;r.shuffle(kinds)
    for i,k in enumerate(kinds): items.append((k,t0+i*.33+r.uniform(-.05,.05),[150,345,540,735,930][(i*3+r.randrange(2))%5]+r.uniform(-30,30),r.uniform(0,6)))
    le=items[-1][1]+1.7;assert sum(k=="b" for k,*_ in items)==n
    v.say("How many?",at=le-.1);h=le+2.6;v.say("Nine! I ate every one.",at=h+.1);v.say("Did you get it?");D=v.end()+.4;B=B2("1FA7A0","27B8B0")
    def f(c,t,e):
        paint(c,B)
        if t<t0+.3:
            z=1-sm((t-t0)/.3)
            if z>.02: c.save();c.translate(540,850);c.scale(z,z);bn(c,0,20*math.sin(t*7),3.4,.12*math.sin(t*6));c.restore()
        for k,s,x,a in items:
            u=(t-s)/1.7
            if 0<u<1:
                y=430+u*1050;w=a+t*2.2
                if k=="b": bn(c,x,y,1.05,w)
                elif k=="a": ell(c,x,y,62,58,RED,INK,9);c.move_to(x,y-52);c.line_to(x+10,y-88);c.set_source_rgb(*BR2);c.set_line_width(11);c.stroke();ell(c,x+34,y-78,24,12,GR,INK,6)
                else: ell(c,x,y,60,60,hx("FF8A1F"),INK,9);ell(c,x-18,y-20,12,9,hx("FFC27A"))
        c.rectangle(0,1440,1080,480);c.set_source_rgb(*hx("17827D"));c.fill()
        if t<le: title(c,"COUNT ONLY","THE BANANAS",1,punch(t))
        elif t<h: title(c,"HOW MANY?",str(3-int(min(2.99,(t-le)/(h-le)*3))),reveal(t,le-.1));[text(c,s,[230,540,850][i],900,210,Y,back((t-le-i*.1)/.3) if t>le+i*.1 else 0) for i,s in enumerate(("8","9","10"))]
        else: title(c,"THERE WERE","NINE!",reveal(t,h));[bn(c,240+(i%3)*300,680+(i//3)*230,1.35*(back((t-h-i*.07)/.3) if t>h+i*.07 else .001),.15*math.sin(t*5+i)) for i in range(9)]
        mon(c,"happy" if t>h else "watch",math.sin(t*3),540,1570,.5,t,e)
    return D,f,v,[h-1.7,h-.85],h,()
# T4 pause challenge
def pause():
    v=Track();v.say("Pause the video when the banana is in my mouth!",.1);a=v.now;b=a+8.4;v.say("Too slow?",at=a+3.2);v.say("So close!",at=a+5.8);v.say("Did you do it? Show me in the comments!",at=b+.1);D=v.end()+.4;B=B2("6C5CE7","7C6DF0")
    X=lambda t:540+430*math.sin((t-a)*2*math.pi/1.25*(1+.03*(t-a)))
    def f(c,t,e):
        paint(c,B);go=a<=t<b;x=X(t) if go else (110 if t<a else 540)
        hit=go and abs(x-540)<26
        mk(c,"happy" if t>=b else "watch",(x-540)/430 if t<b else 0,540,1130,1.02,.5)
        if t<b: ell(c,540,1268,92,74,hx("7A1E1E"),INK,12);ell(c,540,1310,52,24,hx("F0787A"))
        c.set_dash([24,18]);c.new_path();c.arc(540,1262,122 if t<b else .1,0,7);c.set_source_rgb(*(GR if hit else RED));c.set_line_width(12);c.stroke();c.set_dash([])
        bn(c,x,1262,1.12,.15*math.sin(t*9)) if t<b else None
        if t<a: title(c,"PAUSE WHEN IT'S","IN MY MOUTH!",1,punch(t));text(c,"READY?",540,520,100,WH,1+.05*math.sin(t*9))
        elif t<b: title(c,"TAP TO PAUSE","NOW!" if hit else "WAIT...",1,1.15 if hit else 1,hx("7BE07B") if hit else Y);bar(c,t-a,b-a,440)
        else: title(c,"DID YOU","FEED ME?",reveal(t,b));confetti(c,t-b)
    return D,f,v,[],b,()
# T5 shadow match
def shad(c,x,y,k,col,ears=(1,1),tuft=3,arm=1,tail=1,cap=0):
    c.save();c.translate(x,y);c.scale(k,k);F=lambda *a:ell(c,*a,col)
    if tail: c.move_to(150*tail,330);c.curve_to(330*tail,330,330*tail,120,250*tail,130);c.set_source_rgb(*col);c.set_line_width(38);c.set_line_cap(C.LINE_CAP_ROUND);c.stroke()
    F(0,330,175,170);F(0,0,238,228)
    for s,u in((-1,ears[0]),(1,ears[1])):
        if u: F(s*245,10,80*u,86*u)
    for s in(-1,0,1)[:tuft]: c.move_to(s*50-30,-205);c.curve_to(s*60-24,-290,s*80,-310,s*95,-325);c.curve_to(s*90+20,-280,s*50+36,-240,s*50+32,-200);c.close_path();c.set_source_rgb(*col);c.fill()
    for s in(-1,1):
        up=arm if s>0 else -arm
        c.move_to(s*120,300);c.line_to(s*300,300-150*up);c.set_source_rgb(*col);c.set_line_width(66);c.set_line_cap(C.LINE_CAP_ROUND);c.stroke()
    c.restore()
def shadow():
    v=Track();v.say("Help! I lost my shadow. Which one is mine?",.2);h=8.8;v.say("Look at my arms, my tail, and my ears.",at=4.2);v.say("It was C! The others are fakes.",at=h+.1);v.say("Did you pick the right one?");D=v.end()+.4;B=B2("F2A33A","F7B455");O=[dict(arm=-1,tail=1),dict(arm=1,tail=-1),dict(arm=1,tail=1),dict(arm=1,tail=1,tuft=2,ears=(1,.62))]
    def f(c,t,e):
        paint(c,B);b=6*math.sin(t*4);panel(c,330,455,420,470,hx("FFF4DF"))
        shad(c,540,650+b,.46,BR,arm=1,tail=1);c.save();c.translate(0,b);head(c,540,650,.46,look=math.sin(t*2));c.restore()
        for i,o in enumerate(O):
            x,y=(290,1140) if i==0 else (790,1140) if i==1 else (290,1570) if i==2 else (790,1570)
            ok=i==2 and t>h;panel(c,x-215,y-190,430,395,GR if ok else WH);shad(c,x,y-35,.36*(1+(.06*math.sin(t*9) if ok else 0)),INK,**o);text(c,"ABCD"[i],x-160,y-130,78,Y)
            if t>h and i!=2: rr(c,x-215,y-190,430,395,36);c.set_source_rgba(.1,.05,0,.55);c.fill()
        if t<h: title(c,"WHICH SHADOW","IS MINE?",1,punch(t)) if t<h-3 else title(c,"PICK ONE!",str(3-int(min(2.99,t-h+3))))
        else: title(c,"IT WAS","C!",reveal(t,h))
    return D,f,v,[h-3,h-2,h-1],h,()
# T6 number pattern
def pattern():
    q=[2,6,12,20];assert [n*(n+1) for n in range(1,6)]==q+[30]
    v=Track();v.say("Two, six, twelve, twenty. What comes next?",.2);h=v.now+4.8;v.say("Thirty! Look at the gaps.",at=h+.1);g=v.say("Plus four, plus six, plus eight, plus ten!");v.say("Too easy? Then share it.");D=v.end()+.4;B=B2("23513F","2A5E4A")
    def f(c,t,e):
        paint(c,B);X_=[150,345,540,735,930]
        for i in range(5):
            k=1+.12*max(0,1-abs(t-.45-i*.42)/.2);c.save();c.translate(X_[i],800+12*math.sin(t*3+i));c.scale(k,k);c.translate(-X_[i],-800);panel(c,X_[i]-90,695,180,210,Y if i==4 else WH);text(c,str((q+[30])[i]) if i<4 or t>h else "?",X_[i],800,104,WH if i<4 else (GR if t>h else RED),1,0,18);c.restore()
        if t>g:
            for i in range(4):
                k=back((t-g-i*.45)/.3) if t>g+i*.45 else 0
                if k: text(c,f"+{4+2*i}",(X_[i]+X_[i+1])/2,1010,86,hx("7BE07B"),k,0,18)
        if t<h: bar(c,t,h);title(c,"WHAT COMES","NEXT?",1,punch(t))
        else: title(c,"THE ANSWER IS","30!",reveal(t,h));confetti(c,t-h)
        mon(c,"happy" if h<t<h+1.5 else "watch",math.sin(t*2),540,1375,.66,t,e)
    return D,f,v,[h-3,h-2,h-1],h,()
# T7 bistable dot globe
def globe():
    v=Track();v.say("Which way is this ball spinning? Left, or right?",.2);v.wait(2.3);a=v.say("Your friend may see the opposite!");v.say("Now tell yourself, other way. Keep looking.");v.wait(2.);T=v.now;v.say("There is no right answer! It is just flat dots.");v.say("What did you see first? Left, or right?");D=v.end()+.3
    g=np.random.default_rng(4);n=420;z=g.uniform(-1,1,n);ph=g.uniform(0,2*np.pi,n);r_=np.sqrt(1-z*z)
    def f(c,t,e):
        c.set_source_rgb(*hx("14141C"));c.paint();x=540+400*r_*np.sin(ph+t*1.25);y=900+400*z
        for u,w in zip(x,y): ell(c,u,w,8,8,WH)
        if t<a: title(c,"SPINNING LEFT","OR RIGHT?",1,punch(t))
        elif t<T: title(c,"CAN YOU MAKE IT","SWITCH?",reveal(t,a) if t<a+.4 else 1)
        else: title(c,"BOTH ARE RIGHT!","IT'S JUST DOTS",reveal(t,T))
        mon(c,"watch",math.sin(t*2),540,1590,.42,t,e)
    return D,f,v,[],T,()
# W1 digits
def digits():
    v=Track();v.say("Find the six. Hiding in all these nines!",.15);v.say("Hurry! They are moving!");h=9.;v.say("Here! Sneaky little six.",at=h+.15);v.say("Follow me, for a harder one.");D=v.end()+.4;nx,ny=8,8;odd=(5,2);B=B2("D6457A","E3578A");pos=lambda i,j:(95+127*i,560+122*j)
    def f(c,t,e):
        paint(c,B);q=t-h
        for i in range(nx):
            for j in range(ny): x,y=pos(i,j);text(c,"6" if (i,j)==odd else "9",x+7*math.sin(t*3+j),y+7*math.cos(t*3+i),104,WH,1,.09*math.sin(t*4+i+j),16)
        if t<h: bar(c,t,h);title(c,"63 NINES","FIND THE 6!",1,punch(t)) if t<h-3 else title(c,"FOUND IT?",str(3-int(min(2.99,t-h+3))))
        else: c.set_source_rgba(0,0,0,.62*sm(q/.2));c.paint();x,y=pos(*odd);z=reveal(t,h);ell(c,x,y,170*z,170*z,Y,INK,12);text(c,"6",x,y,230,WH,z);title(c,"HERE IT IS!","SNEAKY 6",z)
        mon(c,"shock" if 0<q<.8 else "watch",0,540,1700,.33,t,e)
    return D,f,v,[h-3,h-2,h-1],h,()
# W2 motion induced blindness
def vanish():
    v=Track();v.say("Stare at the green dot. Do not look away.",.3);v.wait(2.6);a=v.say("Are the yellow dots disappearing?");v.wait(2.6);v.say("I did not touch them. Promise!");v.wait(2.2);T=v.now;v.say("Look at them now. They never left!");v.say("Your brain deleted them.");D=v.end()+.4;r=np.random.default_rng(1)
    def f(c,t,e):
        c.set_source_rgb(0,0,0);c.paint();c.save();c.translate(540,900);go=t<T
        c.save();c.rotate(t*1.5 if go else T*1.5)
        c.set_source_rgba(*hx("2F55FF"),1 if go else .25);c.set_line_width(10)
        for i in range(-3,4):
            for j in range(-3,4): x,y=i*125,j*125;c.move_to(x-28,y);c.line_to(x+28,y);c.move_to(x,y-28);c.line_to(x,y+28)
        c.stroke();c.restore();ell(c,0,0,13,13,hx("35E06A") if int(t*4)%2 or not go else hx("0F7A35"))
        k=1 if go else 1.6+.3*math.sin(t*8)
        for q in range(3): w=-math.pi/2+q*2*math.pi/3;ell(c,265*math.cos(w),265*math.sin(w),14*k,14*k,hx("FFEB3B"))
        c.restore()
        if t<a: title(c,"STARE AT THE","GREEN DOT",1,punch(t),hx("35E06A"))
        elif t<T: title(c,"WHERE DID THE","YELLOW DOTS GO?")
        else: title(c,"THEY NEVER","MOVED!",reveal(t,T))
        mon(c,"shock" if T<t<T+.8 else "watch",0,540,1640,.4,.5,e)
    return D,f,v,[],T,()
# W3 pattern memory
def simon():
    v=Track();v.say("Watch my pattern. Then you repeat it!",.1);S_=[0,2,1,3,0,1];t0=v.now+.1;st=[t0+i*.72 for i in range(6)];a=st[-1]+.8;v.say("Your turn! Say the colours.",at=a);h=a+5.2;v.say("Here is the answer.",at=h);rs=[h+1.5+i*.5 for i in range(6)];v.say("All six? You are a genius monkey!",at=rs[-1]+.6);D=v.end()+.4;B=B2("33333D","3D3D49");CO=[("RED","FF4B3E"),("BLUE","3D8BFF"),("GREEN","35C759"),("YELLOW","FFD60A")]
    P0=[(300,740),(780,740),(300,1170),(780,1170)];print("simon:",[CO[i][0] for i in S_])
    def f(c,t,e):
        paint(c,B);on=-1
        for L in(st,rs):
            for i,s in enumerate(L):
                if s<=t<s+(.5 if L is st else .4): on=S_[i]
        for i,(x,y) in enumerate(P0):
            col=hx(CO[i][1]);k=1.06 if i==on else 1;c.save();c.translate(x,y);c.scale(k,k);rr(c,-215,-195,430,390,60);c.set_source_rgb(*(col if i==on else [u*.36 for u in col]));c.fill_preserve();c.set_source_rgb(*(WH if i==on else INK));c.set_line_width(14);c.stroke();c.restore()
        if t<a: title(c,"REMEMBER","THE PATTERN",1,punch(t))
        elif t<h: title(c,"YOUR TURN!","SAY 6 COLOURS",reveal(t,a));bar(c,t-a,h-a)
        else:
            title(c,"DID YOU GET","ALL SIX?",reveal(t,h))
            for i,s in enumerate(rs):
                if t>s: ell(c,240+i*120,455,42*reveal(t,s),42*reveal(t,s),hx(CO[S_[i]][1]),INK,8)
        mon(c,"happy" if t>rs[-1] else "watch",0,540,1590,.45,t,e)
    return D,f,v,st,h,()
# W4 monkey race
def race():
    v=Track();v.say("Four monkeys, one banana. Who wins? Pick now!",.2);a=v.now;h=a+8.6;v.say("Go go go!",at=a);v.say("Red is fast! Wait... look at blue!",at=a+3.);v.say("Oh! Green came from the back!",at=h+.1);v.say("Did you pick the winner?");D=v.end()+.4;B=B2("2FA36B","3DB07A")
    CO=[hx("E8432E"),hx("2F7FE0"),hx("2FD05B"),hx("FFD23A")];N=["RED","BLUE","GREEN","YELLOW"];KF=[(0,.2,.5,.62,.72,.9),(0,.12,.28,.6,.8,.93),(0,.08,.2,.36,.62,1.),(0,.16,.34,.48,.66,.86)]
    def pr(i,u): x=cl(u)*5;j=min(4,int(x));return KF[i][j]+(KF[i][j+1]-KF[i][j])*(x-j)
    def f(c,t,e):
        paint(c,B);u=(t-a)/(h-a)
        for i in range(4):
            x=165+250*i;rr(c,x-112,470,224,1130,30);c.set_source_rgb(*hx("C98B4A"));c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(9);c.stroke()
            for j in range(8): c.rectangle(x-110+(j%8)*27.5,560,27.5,27);c.set_source_rgb(*(WH if (j)%2 else INK));c.fill()
        bn(c,540,505,1.0,.15*math.sin(t*6)) if t<h else None
        for i in range(4):
            x=165+250*i;p=pr(i,u);y=1470-p*(1470-650);run=a<t<h;y-=16*abs(math.sin(t*13+i)) if run else 4*math.sin(t*5+i);hd(c,x,y,.33*(1.12+.05*math.sin(t*9) if i==2 and t>h else 1),cap=CO[i],mouth=1 if i==2 or t<h else -1);text(c,N[i],x,1650,50,CO[i],1,0,14)
        if t<a: title(c,"WHO WINS?","PICK NOW!",1,punch(t))
        elif t<h: L=max(range(4),key=lambda i:pr(i,u));title(c,"IN THE LEAD:",N[L],1,1,CO[L])
        else: title(c,"GREEN WINS!","DID YOU PICK IT?",reveal(t,h));confetti(c,t-h)
        mon(c,"happy" if t>h else "watch",0,540,1815,.26,t,e)
    return D,f,v,[],h,()
# W5 balance logic
def scale():
    v=Track();v.say("Which one is the heaviest?",.1);a=v.say("The apple beats the banana.",.25);b=v.say("The coconut beats the apple.",.25);d=v.say("But the melon is lighter than the banana!",.2);h=v.now+4.2;v.say("The coconut! Melon was a trick.",at=h+.1);v.say("Who said melon? Be honest!");D=v.end()+.4;B=B2("2D7DD2","3C8BDD")
    def it(c,k,x,y,z):
        c.save();c.translate(x,y);c.scale(z,z)
        if k=="b": bn(c,0,0,1.)
        if k=="a": ell(c,0,0,60,57,RED,INK,9);c.move_to(0,-50);c.line_to(9,-84);c.set_source_rgb(*BR2);c.set_line_width(11);c.stroke();ell(c,32,-74,23,11,GR,INK,6)
        if k=="c": ell(c,0,0,64,62,hx("7A4A25"),INK,9);[ell(c,u,w,8,10,INK) for u,w in((-16,-14),(14,-16),(0,10))]
        if k=="m":
            ell(c,0,0,84,68,hx("3FA34D"),INK,9)
            for u in(-44,-15,15,44): c.move_to(u,-math.sqrt(1-(u/84)**2)*62);c.curve_to(u*1.25+8,-20,u*1.25-8,20,u,math.sqrt(1-(u/84)**2)*62);c.set_source_rgb(*hx("1F6B30"));c.set_line_width(9);c.stroke()
        c.restore()
    def f(c,t,e):
        paint(c,B)
        for t0,y,l,r_ in((a,560,"a","b"),(b,810,"c","a"),(d,1060,"m","b")):
            k=back((t-t0+.1)/.3) if t>t0-.1 else 0
            if k<=0: continue
            tl=.17*sm((t-t0-.25)/.5)*(-1 if l!="m" else 1);c.save();c.translate(540,y+60);c.scale(k,k);c.move_to(-48,95);c.line_to(0,0);c.line_to(48,95);c.close_path();c.set_source_rgb(*Y);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(9);c.stroke();c.rotate(tl);rr(c,-330,-12,660,24,12);c.set_source_rgb(*WH);c.fill_preserve();c.set_source_rgb(*INK);c.stroke();it(c,l,-250,-84,1);it(c,r_,250,-84,1);c.restore()
        if t<a: [it(c,k,190+i*233,800-45*abs(math.sin(t*6+i*.8)),1.35) for i,k in enumerate('bamc')]
        if t<h: title(c,"WHICH IS","HEAVIEST?",1,punch(t));bar(c,t,h,1275)
        else: c.set_source_rgba(0,0,0,.55*sm((t-h)/.2));c.paint();z=reveal(t,h);ell(c,540,850,270*z,270*z,Y,INK,14);it(c,"c",540,850,2.9*z);title(c,"THE COCONUT!","MELON = LIGHTEST",z)
        mon(c,"shock" if 0<t-h<.8 else "watch",0,540,1560,.5,t,e)
    return D,f,v,[h-3,h-2,h-1],h,()
# W6 double word
def double():
    v=Track();v.say("Read this out loud. One time.",.2);v.wait(3.);v.say("Easy? Read it again. Slowly.",.2);v.wait(3.);h=v.now;v.say("There are two words, the!",at=h+.1);v.say("Your brain skipped one. Now test a friend!");D=v.end()+.4;B=B2("E8743B","F28349");L=["A MONKEY","IN THE","THE BANANA","TREE"]
    def f(c,t,e):
        paint(c,B);panel(c,90,480,900,720,hx("FFFDF4"))
        c.select_font_face("Poppins",C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD);c.set_font_size(112)
        for i,s in enumerate(L):
            y=610+i*155;w=c.text_extents(s)[2];c.set_font_size(112);x=540-w/2
            for wd in s.split():
                q=wd=="THE" and t>h;z=c.text_extents(wd)[2]
                if q: k=reveal(t,h);rr(c,x-14,y-58*k,z+30,116*k,20);c.set_source_rgb(*Y);c.fill()
                c.move_to(x,y+40);c.set_source_rgb(*(RED if q else INK));c.show_text(wd);x+=c.text_extents(wd+" ")[4]
        if t<h: title(c,"READ THIS","OUT LOUD",1,punch(t));bar(c,t,h)
        else: title(c,"THE THE!","DID YOU SEE IT?",reveal(t,h))
        mon(c,"shock" if 0<t-h<.8 else "watch",0,540,1475,.56,t,e)
    return D,f,v,[],h,()
# W7 matchsticks
SEG=dict(zip("0123456789",("abcdef","bc","abdeg","abcdg","bcfg","acdfg","acdefg","abc","abcdefg","abcdfg")))
def match():
    n=lambda s:sum(len(SEG[x]) for x in s);assert n("8")==n("6")+1 and n("0")==n("6") and 8-4==4 and 0+4==4
    v=Track();v.say("Six plus four is four? No way!",.15);v.say("Move just one stick, to fix it.");h=v.now+5.;v.say("Take one from the plus. Eight minus four, is four!",at=h+.1);v.say("There is another answer. Can you find it?");D=v.end()+.4;B=B2("3B2F63","44376F");w,l=26,112
    def st(c,x,y,a,hot=0):
        c.save();c.translate(x,y);c.rotate(a);rr(c,-l/2,-w/2,l,w,10);c.set_source_rgb(*hx("F3C98B"));c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(7);c.stroke();ell(c,l/2-6,0,21,19,RED if not hot else GR,INK,7);c.restore()
    g=l*.5+13;SP_=dict(a=(0,-2*g,0),b=(g,-g,math.pi/2),c=(g,g,math.pi/2),d=(0,2*g,0),e=(-g,g,math.pi/2),f=(-g,-g,math.pi/2),g=(0,0,0));X6,XP,X4,XE,XR=145,345,535,735,930
    def f(c,t,e):
        paint(c,B);panel(c,30,540,1020,560,hx("FFF4DF"));Y0=820;p=sm((t-h-.5)/.9)
        for x,s in((X6,"6"),(X4,"4"),(XR,"4")):
            for q in SEG[s]: a_=SP_[q];st(c,x+a_[0],Y0+a_[1],a_[2])
        st(c,XP,Y0,0);[st(c,XE,Y0+u,0) for u in(-34,34)]
        bx,by,ba=SP_["b"];x=XP+(X6+bx-XP)*p;y=Y0+by*p-160*math.sin(math.pi*p);st(c,x,y,math.pi/2,t>h)
        if t<h: bar(c,t,h);title(c,"MOVE 1 STICK","FIX THE SUM!",1,punch(t))
        else: title(c,"8 - 4 = 4","THERE'S ANOTHER ONE!",reveal(t,h+1.2) if t>h+1.2 else .001)
        mon(c,"happy" if t>h+1.4 else "watch",math.sin(t*2),540,1410,.62,t,e)
    return D,f,v,[h-3,h-2,h-1],h+1.2,((h+.5,"swish",.9),)
K.ALL.clear();K.ALL.update(tue_a_moons=moons,tue_b_corners=corners,tue_c_rain=rain,tue_d_pause=pause,tue_e_shadow=shadow,tue_f_pattern=pattern,tue_g_globe=globe,wed_a_digits=digits,wed_b_vanish=vanish,wed_c_simon=simon,wed_d_race=race,wed_e_scale=scale,wed_f_double=double,wed_g_match=match)
if __name__=="__main__":
    if sys.argv[1]=="sheet":
        R=[]
        for n in (sys.argv[3:] or ALL):
            D,f,v,tk,win,ev=ALL[n]();e=v.env(D);R.append(np.hstack([cv2.resize(fr(f,t,e[int(t*30)]),(200,356),interpolation=cv2.INTER_AREA) for t in(.3,D*.35,win-1,win+.9,D-.3)]));print(n,"len",round(D,1),"win",round(win,1))
        if len(R)%2: R.append(R[0]*0)
        cv2.imwrite(sys.argv[2],cv2.cvtColor(np.vstack([np.hstack(R[i:i+2]) for i in range(0,len(R),2)]),cv2.COLOR_RGB2BGR))
    else: make(sys.argv[1],sys.argv[2])
