"three sample business videos (made-up brands). python3 biz.py sheet out.png | biz.py <name> out.mp4"
import week2 as K
from week2 import *
import voice as VV
class T2(Track):
    def __init__(s,vo): super().__init__();s.vo=vo
    def say(s,x,gap=.22,at=None,speed=1.0):
        a=VV.say(x,speed,1.0,s.vo);t=s.now if at is None else at;s.L.append((t,a));s.now=t+len(a)/SR+gap;return t
def tx(c,s,x,y,z,f,k=1.,al="c",mw=940,face="Poppins",a=1.):
    if k<=.01:return
    c.select_font_face(face,C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD);c.set_font_size(z);e=c.text_extents(s)
    if e[2]>mw: z*=mw/e[2];c.set_font_size(z);e=c.text_extents(s)
    c.save();c.translate(x,y);c.scale(k,k);c.move_to({"c":-e[2]/2-e[0],"l":0}[al],z*.35);c.set_source_rgba(*f,a);c.show_text(s);c.restore()
def box(c,x,y,w,h,r,f,a=1.): rr(c,x,y,w,h,r);c.set_source_rgba(*f,a);c.fill()
def pill(c,s,x,y,z,bgc,f,k=1.,pad=54):
    if k<=.01:return
    c.select_font_face("Poppins",C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD);c.set_font_size(z);w=c.text_extents(s)[2]+2*pad;c.save();c.translate(x,y);c.scale(k,k);box(c,-w/2,-z*.95,w,z*1.9,z*.95,bgc);c.restore();tx(c,s,x,y,z,f,k,mw=2000)
def E(c,x,y,rx,ry,f,a=1.): c.save();c.translate(x,y);c.scale(rx,ry);c.new_path();c.arc(0,0,1,0,7);c.restore();c.set_source_rgba(*f,a);c.fill()
def sample(c,f): tx(c,"SAMPLE VIDEO  •  MADE-UP BRAND",540,1845,30,f,1,a=.75)
pop=lambda t,t0,d=.35: back((t-t0)/d) if t>t0 else 0
fall=lambda t,t0: -900*(1-min(1,(t-t0)/.38))**2 if t>t0 else None
CR=hx("FFF4DF");DK=hx("2B1A12")
# ---------------------------------------------------------------- 1 restaurant
def food():
    v=T2("bf_emma");v.say("Still skipping breakfast?",.2);a=v.say("Hot coconut rice.",.12);b=v.say("Crispy ikan bilis, and peanuts.",.12);d=v.say("A perfect egg.",.12);s=v.say("And our sambal. Slow cooked, every morning.",.3)
    o=v.say("Nasi lemak and teh tarik, six ringgit ninety.",.3);w=v.say("WhatsApp us, and skip the queue!");D=v.end()+1.;win=o
    R=random.Random(2);ik=[(R.uniform(-105,105),R.uniform(-55,55),R.uniform(0,3)) for _ in range(26)];nut=[(R.uniform(-90,90),R.uniform(-45,45)) for _ in range(11)]
    G=hx("0E5A45");LF=hx("2F9E5B")
    def f(c,t,e):
        c.set_source_rgb(*(G if t<o else hx("D8362A")));c.paint();q=sm((t-o)/.35);sh=8*math.sin(t*1.6);z=1-.16*q;c.save();c.translate(540,980-70*q);c.scale(z,z);c.rotate(.02*math.sin(t*1.3))
        for i in range(12): c.save();c.rotate(i*math.pi/6+t*.05);c.move_to(0,0);c.line_to(1500,-190);c.line_to(1500,190);c.close_path();c.set_source_rgba(1,1,1,.045);c.fill();c.restore()
        E(c,14,30,452,452,(0,0,0),.22);E(c,0,0,450,450,CR);E(c,0,0,405,405,hx("F3E2C2"));E(c,0,0,385,385,LF)
        for i in range(-6,7): c.move_to(i*58-60,-380);c.line_to(i*58+60,380)
        c.save();c.new_path();c.arc(0,0,385,0,7);c.clip();c.set_source_rgba(0,.25,.1,.22);c.set_line_width(7)
        for i in range(-7,8): c.move_to(i*58-70,-390);c.line_to(i*58+70,390);c.stroke()
        c.restore()
        # cucumber, always there
        for i in range(4):
            x,y=-285+i*34,205+i*36;E(c,x,y,62,62,hx("2E7D3A"));E(c,x,y,52,52,hx("CDEBB0"))
            for j in range(6): E(c,x+26*math.cos(j*1.047),y+26*math.sin(j*1.047),5,9,hx("9CCB7C"))
        y=fall(t,a)
        if y is not None:
            E(c,-20,y-45+14,205,170,(0,0,0),.18);E(c,-20,y-45,205,170,hx("FFFDF6"))
            for i in range(60): u=R2[i];E(c,-20+u[0]*170,y-45+u[1]*135,11,6,hx("ECE3CF"))
        y=fall(t,b)
        if y is not None:
            for x,yy,r in ik: c.save();c.translate(210+x,y+165+yy);c.rotate(r);E(c,0,0,44,9,hx("B98645"));E(c,30,0,8,7,hx("8A5A28"));c.restore()
            for x,yy in nut: E(c,205+x,y+165+yy,20,14,hx("C5703A"));E(c,200+x,y+161+yy,8,5,hx("E3A070"))
        y=fall(t,d)
        if y is not None: E(c,215,y-155+9,138,108,(0,0,0),.18);E(c,215,y-155,138,108,WH);E(c,222,y-160,66,62,hx("FFA51F"));E(c,204,y-180,18,12,hx("FFD27A"))
        y=fall(t,s)
        if y is not None:
            E(c,-40,y+225,150,96,hx("8E1710"));E(c,-40,y+216,138,84,hx("C9261A"))
            for i in range(16): u=R2[i];E(c,-40+u[0]*112,y+214+u[1]*62,12,6,hx("F2694A") if i%2 else hx("8E1710"))
        c.restore()
        if t>a+.4 and t<o:
            for i in range(3):
                p=(t*.5+i/3)%1;x0=440+i*80;c.move_to(x0,900-p*260);c.curve_to(x0+40,860-p*260,x0-40,810-p*260,x0+10+12*math.sin(t*2),760-p*260);c.set_source_rgba(1,1,1,.55*math.sin(math.pi*p));c.set_line_width(17);c.set_line_cap(C.LINE_CAP_ROUND);c.stroke()
        if t<a: tx(c,"STILL SKIPPING",540,235,112,WH,punch(t));tx(c,"BREAKFAST?",540,365,140,Y,punch(t))
        elif t<o:
            z=[(a,"HOT COCONUT RICE"),(b,"CRISPY IKAN BILIS"),(d,"PERFECT EGG"),(s,"SLOW-COOKED SAMBAL")];q_=[u for u in z if u[0]<=t][-1];i=z.index(q_);tx(c,q_[1],540,300,104,WH,pop(t,q_[0]-.1))
            for j in range(4): E(c,435+j*70,420,14,14,Y if j<=i else WH,1 if j<=i else .3)
        else:
            tx(c,"NASI LEMAK + TEH TARIK",540,215,76,WH,pop(t,o));tx(c,"RM6.90",540,370,230,Y,pop(t,o+.15))
        if t>w-.1:
            pill(c,"WhatsApp to order",540,1480,64,hx("1FAF5A"),WH,pop(t,w-.1)*(1+.025*math.sin(t*8)));tx(c,"Open daily 7am - 11am",540,1610,46,WH,pop(t,w+.2))
        tx(c,"SAMBAL LANE",540,1720,60,CR);sample(c,WH)
    return D,f,v,[],win,((a-.1,"swish",.35),(b-.1,"swish",.35),(d-.1,"swish",.35),(s-.1,"swish",.35))
_r=random.Random(9);R2=[]
while len(R2)<60:
    u=(_r.uniform(-1,1),_r.uniform(-1,1))
    if u[0]**2+u[1]**2<.9: R2.append(u)
# ---------------------------------------------------------------- 2 tuition centre
def tuition():
    assert 8+8/4*2==12
    v=T2("bf_emma");v.say("Can your child solve this, in five seconds?",.1);g=v.now;h=g+4.6;v.say("The answer is, twelve!",at=h+.05);s=v.say("Divide and multiply first. Then add.",.3);o=v.say("If they said eight, we can help. Small classes, patient teachers.",.3);w=v.say("Book a free trial class today!");D=v.end()+1.
    NV=hx("14244F");BL=hx("2F6BFF")
    def f(c,t,e):
        c.set_source_rgb(*hx("F4F7FF"));c.paint();c.set_source_rgba(*BL,.09);c.set_line_width(3)
        for i in range(0,20): c.move_to(0,i*100+20);c.line_to(1080,i*100+20);c.stroke()
        for i in range(0,12): c.move_to(i*100,0);c.line_to(i*100,1920);c.stroke()
        box(c,0,0,1080,475,0,NV)
        if t<h: tx(c,"CAN YOUR CHILD",540,205,100,WH,punch(t));tx(c,"SOLVE THIS?",540,335,132,Y,punch(t))
        elif t<o: tx(c,"THE ANSWER IS",540,190,84,WH,pop(t,h));tx(c,"12",540,335,220,Y,pop(t,h))
        else: tx(c,"SMALL CLASSES.",540,205,104,WH,pop(t,o));tx(c,"PATIENT TEACHERS.",540,335,104,Y,pop(t,o+.12))
        if t<o:
            box(c,82,612,936,420,44,NV,.12);box(c,70,596,940,420,44,WH);hl=t>s;P_=[("8",150,0),("+",285,0),("8",420,1),("÷",550,1),("4",680,1),("×",805,1),("2",930,1)]
            if hl: box(c,355,700,635*sm((t-s)/.4),210,40,hx("FFE58A"))
            for i,(z,x,k) in enumerate(P_): tx(c,z,x,805,190,BL if hl and k else NV,1+.05*math.sin(t*5-i*.7) if t<h else 1)
            if hl: tx(c,"1st: 8 ÷ 4 × 2 = 4",540,1120,72,BL,pop(t,s+.2));tx(c,"2nd: 8 + 4 = 12",540,1225,72,NV,pop(t,s+1.3))
            elif t<h:
                r=max(0,1-(t-g)/4.6) if t>g else 1;c.new_path();c.arc(540,1300,165,0,7);c.set_source_rgb(*hx("D5DEF5"));c.set_line_width(38);c.stroke();c.new_path();c.arc(540,1300,165,-math.pi/2,-math.pi/2+2*math.pi*r);c.set_source_rgb(*(RED if r<.4 else BL));c.set_line_cap(C.LINE_CAP_ROUND);c.stroke();tx(c,str(max(1,math.ceil(r*5))),540,1300,170,NV)
            else: confetti(c,t-h)
        else:
            for i,(col,n) in enumerate(((hx("FFB43A"),"Maths"),(hx("34C08B"),"Science"),(hx("FF6B7D"),"English"))):
                k=pop(t,o+.25+i*.22)
                if k: c.save();c.translate(540,650+i*215);c.scale(k,k);box(c,-440,-88,880,176,40,col);c.restore();E(c,185,650+i*215,52*k,52*k,WH);tx(c,"✓",185,650+i*215,64,col,k,face="DejaVu Sans");tx(c,n,280,650+i*215,82,WH,k,"l")
        if t>w-.1: pill(c,"Book a FREE trial class",540,1455,60,RED,WH,pop(t,w-.1)*(1+.025*math.sin(t*8)));tx(c,"Standard 1 to Form 5",540,1585,48,NV,pop(t,w+.2))
        tx(c,"BRIGHT STEPS TUITION",540,1720,58,NV);sample(c,NV)
    return D,f,v,[g+1.6,g+2.6,g+3.6],h,()
# ---------------------------------------------------------------- 3 property agent
def house():
    v=T2("bm_george");v.say("Three things to check, before you buy a house.",.25);a=v.say("One. Turn on every tap. Weak water pressure is hard to fix.",.25);b=v.say("Two. Visit at night. Check the parking, and the noise.",.25);d=v.say("Three. Ask about the monthly maintenance fee.",.3);w=v.say("Save this, and message me before your next viewing.");D=v.end()+1.
    GD=hx("F2B84B");NV=hx("10233A");st=[(random.Random(i).uniform(0,1080),random.Random(i+50).uniform(500,900)) for i in range(45)]
    def f(c,t,e):
        n=sm((t-b+.1)/.5)*(1-sm((t-d+.1)/.5));sky=[hx("BFE3F5")[i]*(1-n)+hx("1A2B52")[i]*n for i in range(3)];c.set_source_rgb(*sky);c.paint()
        for x,y in st: E(c,x,y,4,4,WH,n*(.6+.4*math.sin(t*4+x)))
        E(c,860,640+260*n,80,80,hx("FFD75E"),1-n);E(c,860,900-280*n,70,70,hx("F5F1DC"),n);E(c,890,885-280*n,62,62,sky,n)
        for i in range(3): x=(i*470+t*22)%1400-160;[E(c,x+u,590+i*70+w_,r,r*.62,WH,.8*(1-n)) for u,w_,r in((-60,8,60),(0,-12,80),(66,8,56))]
        k=1-.35*n;gr=[u*k for u in hx("6DBB63")];c.rectangle(0,1290,1080,700);c.set_source_rgb(*gr);c.fill();c.rectangle(0,1420,1080,150);c.set_source_rgb(*[u*k for u in hx("5B6472")]);c.fill()
        for i in range(8): c.rectangle((i*170-t*0)%1360-60,1488,90,12);c.set_source_rgba(1,1,1,.8);c.fill()
        g=back(min(1,(t+.15)/.5));c.save();c.translate(540,1330);c.scale(1,g)
        sh=lambda h_:[u*k for u in hx(h_)]
        c.rectangle(-300,-390,600,390);c.set_source_rgb(*sh("FFF3E0"));c.fill();c.rectangle(-300,-30,600,30);c.set_source_rgb(*sh("D9C7A8"));c.fill()
        c.move_to(-365,-385);c.line_to(0,-610);c.line_to(365,-385);c.close_path();c.set_source_rgb(*sh("C8553D"));c.fill()
        c.rectangle(-62,-215,124,215);c.set_source_rgb(*sh("6B4128"));c.fill();E(c,38,-105,9,9,GD)
        wl=[hx("9AD3F0")[i]*(1-n)+hx("FFDF7A")[i]*n for i in range(3)]
        for x in(-245,115): c.rectangle(x,-300,130,125);c.set_source_rgb(*wl);c.fill_preserve();c.set_source_rgb(*sh("FFFFFF"));c.set_line_width(12);c.stroke();c.move_to(x+65,-300);c.line_to(x+65,-175);c.stroke()
        c.restore()
        if a<=t<b-.1: # tap
            p=pop(t,a);c.save();c.translate(540,900);c.scale(p,p);E(c,0,20,235,235,WH);E(c,0,20,215,215,hx("E5F4FC"));M=hx("7C8A99")
            c.rectangle(-150,-60,190,56);c.rectangle(-16,-60,56,110);c.rectangle(-80,-112,30,60);c.set_source_rgb(*M);c.fill();box(c,-125,-135,120,34,17,RED)
            for i in range(3): q=(t*1.3+i/3)%1;E(c,12,75+q*120,13,19,hx("2F9BE8"),1-q*.6)
            c.restore()
        if b<=t<d-.1:
            for i in range(3): x=(t*150+i*430)%1500-220;box(c,x,1440,190,58,24,[hx("E8432E"),hx("3A8DFF"),hx("F2B84B")][i]);box(c,x+42,1405,100,50,20,hx("DDEBF5"));E(c,x+45,1500,22,22,INK);E(c,x+145,1500,22,22,INK);c.move_to(x+190,1468);c.line_to(x+330,1440);c.line_to(x+330,1510);c.close_path();c.set_source_rgba(1,.95,.6,.35);c.fill()
        if d<=t<w-.1:
            p=pop(t,d);c.save();c.translate(540,900);c.rotate(-.05);c.scale(p,p);box(c,-215,-235,430,470,24,WH);tx(c,"MONTHLY FEE",0,-165,48,NV)
            for i in range(3): box(c,-165,-95+i*62,190+(i%2)*50,22,11,hx("D3DAE2"));box(c,95,-95+i*62,70,22,11,hx("D3DAE2"))
            tx(c,"RM ? ? ?",0,155,82,RED,1+.05*math.sin(t*8));c.restore()
        box(c,0,0,1080,475,0,NV)
        for t0,x,y,t1 in((0,"3 THINGS TO CHECK","BEFORE YOU BUY",a),(a,"1. WATER","TURN ON EVERY TAP",b),(b,"2. NIGHT","PARKING AND NOISE",d),(d,"3. FEES","ASK THE MONTHLY COST",w),(w,"SAVE THIS","FOR YOUR NEXT VIEWING",99)):
            if t0<=t<t1: tx(c,x,540,205,112,GD,punch(t) if t0==0 else pop(t,t0-.1));tx(c,y,540,335,92,WH,punch(t) if t0==0 else pop(t,t0))
        if t>w-.1: pill(c,"Message me for a viewing",540,1650-15,56,GD,NV,pop(t,w-.1)*(1+.025*math.sin(t*8)))
        tx(c,"HOMEKEY PROPERTY",540,1755,56,WH);sample(c,WH)
    return D,f,v,[],w,((a-.1,"swish",.4),(b-.1,"swish",.4),(d-.1,"swish",.4))
K.ALL.clear();K.ALL.update(Restaurant=food,Tuition=tuition,Property=house)
if __name__=="__main__":
    if sys.argv[1]=="sheet":
        R=[]
        for n in ALL:
            D,f,v,tk,win,ev=ALL[n]();print(n,round(D,1));L=sorted([.4]+[t+.9 for t,_ in v.L[1:]]+[D-.3]);L=(L+[D*.5]*8)[:8];R.append(np.hstack([cv2.resize(fr(f,t,0),(250,444),interpolation=cv2.INTER_AREA) for t in L]))
        cv2.imwrite(sys.argv[2],cv2.cvtColor(np.vstack(R),cv2.COLOR_RGB2BGR))
    else: make(sys.argv[1],sys.argv[2])
