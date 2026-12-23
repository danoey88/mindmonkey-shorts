import cairocffi as C, numpy as np, cv2, math, random, subprocess, sys, os, wave
W,H,FPS=1080,1920,30
SX=[250,540,830]; TY=1290          # cup slots, table line
def hx(s): return tuple(int(s[i:i+2],16)/255 for i in (0,2,4))
YEL,YEL2,BR,BR2,FACE,INK,OR,GR,WH=map(hx,("FFC83A","FFB31A","6B3E1F","4A2912","F3C78F","2B1709","F26B1D","2FA84F","FFFFFF"))
cl=lambda x:max(0.,min(1.,x))
sm=lambda x:(lambda u:u*u*(3-2*u))(cl(x))
def back(x): x=cl(x); return 1+2.7*(x-1)**3+1.7*(x-1)**2
# --- shuffle plan: cup 1 hides the banana; it must finish where it started so the video loops
T0=1.15; durs=[max(.27,.56-.021*i) for i in range(17)]; GAP=.05
for seed in range(9999):
    r=random.Random(seed); slot=[0,1,2]; plan=[]; moves=0; last=None
    for d in durs:
        p=r.choice([q for q in ((0,1),(1,2),(0,2)) if q!=last]); last=p
        a=slot.index(p[0]); b=slot.index(p[1]); plan.append((a,b,p,d)); slot[a],slot[b]=slot[b],slot[a]; moves+=1 in (a,b)
    if slot[1]==1 and moves>=12: break
t=T0; SW=[]
for a,b,p,d in plan: SW.append((t,d,a,b,p)); t+=d+GAP
TS=t; T3=TS+.25; TW=T3+2.4; TR=TW+1.35; TE=TR+2.2; N=round(TE*FPS); FINAL=slot
WRONG=0                             # cup the monkey watches and then picks
def cups(t):
    s=[0,1,2]; out=None
    for (st,d,a,b,p) in SW:
        if t<st: break
        if t<st+d:
            u=sm((t-st)/d); out={}
            for c,o,sg in((a,b,1),(b,a,-1)):
                x=SX[s[c]]+(SX[s[o]]-SX[s[c]])*u; out[c]=(x,sg*math.sin(math.pi*u))
            break
        s[a],s[b]=s[b],s[a]
    return [out[c] if out and c in out else (SX[s[c]],0.) for c in range(3)]
def ell(c,x,y,a,b,f,st=None,lw=8):
    c.save();c.translate(x,y);c.scale(a,b);c.arc(0,0,1,0,7);c.restore();c.set_source_rgb(*f)
    if st: c.fill_preserve();c.set_source_rgb(*st);c.set_line_width(lw);c.stroke()
    else: c.fill()
def text(c,s,x,y,size,f,k=1.,rot=0,lw=26):
    if k<=.01:return
    c.save();c.translate(x,y);c.rotate(rot);c.scale(k,k);c.select_font_face("Poppins",C.FONT_SLANT_NORMAL,C.FONT_WEIGHT_BOLD);c.set_font_size(size)
    e=c.text_extents(s);c.move_to(-e[2]/2-e[0],-e[3]/2-e[1]);c.text_path(s);c.set_line_join(C.LINE_JOIN_ROUND)
    c.set_source_rgb(*INK);c.set_line_width(lw);c.stroke_preserve();c.set_source_rgb(*f);c.fill();c.restore()
def surf():
    s=C.ImageSurface(C.FORMAT_ARGB32,W,H);return s,C.Context(s)
BGS,c=surf();c.set_source_rgb(*YEL);c.paint();c.set_source_rgb(*YEL2)
for i in range(0,24,2):
    a=i*math.pi/12;c.move_to(540,760);c.line_to(540+2400*math.cos(a),760+2400*math.sin(a));c.line_to(540+2400*math.cos(a+math.pi/12),760+2400*math.sin(a+math.pi/12));c.close_path();c.fill()
def table(c):
    c.rectangle(0,TY-60,W,H);c.set_source_rgb(*hx("2F8F6B"));c.fill();c.rectangle(0,TY-60,W,18);c.set_source_rgb(*hx("43B287"));c.fill()
    c.rectangle(0,TY+170,W,H);c.set_source_rgb(*hx("21694F"));c.fill()
def banana(c,x,y,r=0):
    c.save();c.translate(x,y);c.rotate(r);c.move_to(-85,-32);c.curve_to(-60,45,45,60,92,-28);c.curve_to(50,8,-30,8,-58,-46);c.close_path()
    c.set_source_rgb(*hx("FFE14D"));c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(9);c.set_line_join(C.LINE_JOIN_ROUND);c.stroke()
    ell(c,-72,-42,14,11,BR2);ell(c,91,-28,9,8,BR2);c.restore()
def cup(c,x,y,k=1.,tilt=0):
    c.save();c.translate(x,y);c.scale(k,k);c.rotate(tilt)
    c.move_to(-122,0);c.line_to(-88,-215);c.curve_to(-84,-240,84,-240,88,-215);c.line_to(122,0);c.curve_to(80,26,-80,26,-122,0);c.close_path()
    c.set_source_rgb(*hx("E8432E"));c.fill_preserve();c.save();c.clip_preserve();c.new_path();c.rectangle(-130,-150,260,55);c.set_source_rgb(*WH);c.fill()
    c.rectangle(55,-260,90,300);c.set_source_rgba(0,0,0,.13);c.fill();c.restore();c.new_path()
    c.move_to(-122,0);c.line_to(-88,-215);c.curve_to(-84,-240,84,-240,88,-215);c.line_to(122,0);c.curve_to(80,26,-80,26,-122,0);c.close_path()
    c.set_source_rgb(*INK);c.set_line_width(10);c.set_line_join(C.LINE_JOIN_ROUND);c.stroke();c.restore()
def monkey(c,mood,look,dy,t):
    c.save();c.translate(540,770+dy)
    c.move_to(-250,560);c.curve_to(-250,260,-150,215,0,215);c.curve_to(150,215,250,260,250,560);c.close_path();c.set_source_rgb(*OR);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(10);c.stroke()
    for s in(-1,1): ell(c,s*245,10,80,86,BR,INK,10);ell(c,s*248,14,46,52,FACE)
    for s in(-1,0,1):                      # hair tuft
        c.move_to(s*34-22,-215);c.curve_to(s*40-20,-275,s*62,-290,s*72,-300);c.curve_to(s*70+16,-262,s*34+30,-240,s*34+26,-210);c.close_path();c.set_source_rgb(*BR);c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(9);c.stroke()
    ell(c,0,0,238,228,BR,INK,10)
    for s in(-1,1): ell(c,s*82,-32,104,110,FACE)
    ell(c,0,92,168,112,FACE)
    blink=mood=="watch" and 1.9<(t%2.7)<2.0
    for s in(-1,1):
        if mood=="happy":
            c.new_path();c.arc(s*80,-20,42,math.pi*1.1,math.pi*1.9);c.set_source_rgb(*INK);c.set_line_width(16);c.set_line_cap(C.LINE_CAP_ROUND);c.stroke()
        elif blink:
            c.move_to(s*80-42,-30);c.line_to(s*80+42,-30);c.set_source_rgb(*INK);c.set_line_width(13);c.stroke()
        else:
            r=60 if mood=="shock" else 52
            ell(c,s*80,-34,r,r+6,WH,INK,8);px=s*80+look*24;py=-34+(0 if mood=="shock" else 24);q=17 if mood=="shock" else 27
            ell(c,px,py,q,q,INK);ell(c,px+7,py-8,6 if q<20 else 9,6 if q<20 else 9,WH)
        o={"watch":0,"shock":-26,"happy":-14}[mood];c.move_to(s*40,-112+o+(10 if mood=="watch" else 0));c.curve_to(s*70,-134+o,s*105,-130+o,s*124,-108+o);c.set_source_rgb(*BR2);c.set_line_width(17);c.set_line_cap(C.LINE_CAP_ROUND);c.stroke()
    ell(c,-17,62,8,6,BR2);ell(c,17,62,8,6,BR2)
    if mood=="happy":
        c.move_to(-88,100);c.curve_to(-60,190,60,190,88,100);c.close_path();c.set_source_rgb(*hx("7A1E1E"));c.fill_preserve();c.set_source_rgb(*INK);c.set_line_width(9);c.stroke();ell(c,0,152,36,16,hx("F0787A"))
    elif mood=="shock": ell(c,0,132,32,42,hx("7A1E1E"),INK,9)
    else:
        c.move_to(-48,120);c.curve_to(-20,136,25,136,52,112);c.set_source_rgb(*INK);c.set_line_width(12);c.stroke()
    c.restore()
rr=random.Random(4);CONF=[(rr.uniform(-1,1),rr.uniform(.5,1.2),rr.uniform(0,6),rr.choice([OR,GR,WH,hx("E8432E"),hx("3A8DFF")])) for _ in range(70)]
def draw(i):
    t=i/FPS; s,c=surf();c.set_source_surface(BGS);c.paint()
    P=cups(t);won=t>=TR and t<TE-.45;mood="happy" if won else("shock" if TW+.3<t<TR else "watch")
    lx=(P[WRONG][0]-540)/290 if t>T0-.3 and t<TR else 0
    if t<T0-.3 or t>=TE-.45: lx=0
    dy=-46*abs(math.sin((t-TR)*8))*(1-cl((t-TR)/1.6)) if won else 5*math.sin(2*math.pi*t/TE*7)
    monkey(c,mood,lx,dy,t);table(c)
    up=[0,0,0]
    up[1]=1-sm((t-.45)/.35) if t<T0 else back((t-TR)/.3) if t>=TR else 0
    if t>=TW: up[WRONG]=sm((t-TW)/.25)*(1-sm((t-TR+.05)/.25))
    order=sorted(range(3),key=lambda k:P[k][1])
    for k in order:
        x,z=P[k];y=TY+60+z*62;ks=1+.13*z
        c.save();c.translate(x,y+4);c.scale(135*ks,24);c.arc(0,0,1,0,7);c.restore();c.set_source_rgba(0,0,0,.25);c.fill()
        if k==1 and up[1]>.02: banana(c,x,y-38,.05*math.sin(t*9)*(won))
        cup(c,x,y-(168 if k==1 else 235)*up[k],ks,(.16*up[k] if k==WRONG else 0))
    if t<T0+2.2 or t>=TE-.45: text(c,"DON'T LOSE",540,250,118,WH);text(c,"THE BANANA!",540,385,118,hx("FFE14D"))
    elif t<TS: text(c,"FASTER...",540,300,120,WH,back((t-T0-2.2)/.3)) if t>T0+4.2 else None
    if T3-.15<=t<TW+.0:
        text(c,"WHICH ONE?",540,250,130,WH,back((t-T3+.15)/.3))
        n=3-int(cl((t-T3)/2.4)*2.999);ph=((t-T3)/.8)%1;text(c,str(n),915,560,210,hx("FFE14D"),1.25-.25*sm(ph*3))
    if T3-.15<=t<TR:
        for q in range(3): text(c,"ABC"[q],SX[q],TY+175,100,WH,back((t-T3+.15-.08*q)/.3))
    if TW+.3<t<TR: text(c,"NOPE!",540,300,170,hx("FF6A55"),back((t-TW-.3)/.25),-.06)
    if won:
        text(c,"DID YOU",540,240,124,WH,back((t-TR-.15)/.3));text(c,"GET IT?",540,380,140,hx("FFE14D"),back((t-TR-.25)/.3))
        a=t-TR
        for vx,vy,ph,col in CONF:
            x=540+vx*760*a**.7;y=1080-1250*vy*a+1150*a*a
            c.save();c.translate(x,y);c.rotate(ph+a*7);c.rectangle(-15,-9,30,18);c.set_source_rgb(*col);c.fill();c.restore()
    s.flush();return cv2.cvtColor(np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4),cv2.COLOR_BGRA2RGB)
def audio():
    SR=44100;n=int(N/FPS*SR);m=np.zeros(n+SR);rg=np.random.default_rng(2)
    def add(x,t,g): i=int(t*SR);m[i:i+len(x)]+=x[:len(m)-i]*g
    def tone(f,d,dec,h=.3): u=np.arange(int(d*SR))/SR;return(np.sin(2*np.pi*f*u)+h*np.sin(4*np.pi*f*u)+h*.5*np.sin(6*np.pi*f*u))*np.exp(-u/dec)*np.minimum(1,u/.004)
    def sw(d): k=int(d*SR);x=np.convolve(rg.standard_normal(k),np.ones(14)/14,"same");return x*np.sin(np.pi*np.arange(k)/k)**2
    def thud(): u=np.arange(int(.18*SR))/SR;return np.sin(2*np.pi*(70*u+3*(1-np.exp(-u*40))))*np.exp(-u*22)
    mid=lambda q:440*2**((q-69)/12)
    add(thud(),.78,.9)
    pat=[60,67,64,67,62,69,65,69];k=0
    for j,(st,d,a,b,p) in enumerate(SW):            # music speeds up with the shuffle
        add(sw(d),st,.75);add(thud(),st+d,.35)
        for e in(0,.5): add(tone(mid(pat[k%8]+12*(j>8)),.25,.09),st+e*(d+GAP),.22);k+=1
        add(tone(mid(36+(j%4)*2),.3,.14),st,.4)
    for q in range(3): add(tone(880 if q<2 else 1175,.2,.05),T3+.8*q,.4);add(tone(440,.12,.03),T3+.8*q+.4,.2)
    add(sw(.25),TW,.6)
    for q,f in enumerate((311,294,277,233)): add(tone(f,.5 if q==3 else .22,.3 if q==3 else .12,.6),TW+.3+q*.19,.3)
    add(sw(.2),TR,.6)
    for q,f in enumerate((72,76,79,84,79,84)): add(tone(mid(f),.5,.2),TR+.05+q*.12,.34)
    for f in(60,64,67): add(tone(mid(f),1.,.4),TR+.77,.16)
    m=m[:n];m[-1500:]*=np.linspace(1,0,1500);m=np.tanh(m*1.3);m*=.88/np.abs(m).max()
    with wave.open("s.wav","wb") as w: w.setparams((1,2,SR,0,"","")) if 0 else (w.setnchannels(1),w.setsampwidth(2),w.setframerate(SR));w.writeframes((m*32767).astype("<i2").tobytes())
if __name__=="__main__":
    print("dur",N/FPS,"final",FINAL,"banana moves",moves,[round(v,2) for v in(TS,TW,TR)])
    if sys.argv[1]=="s":
        ts=[0,T0+.2,SW[9][0]+.14,T3+.5,TW+.8,TR+.7,(N-1)/FPS];cv2.imwrite("sheet.png",cv2.cvtColor(np.hstack([cv2.resize(draw(int(q*FPS)),(400,711),interpolation=cv2.INTER_AREA) for q in ts]),cv2.COLOR_RGB2BGR))
    else:
        audio();p=subprocess.Popen(f"ffmpeg -y -loglevel error -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {FPS} -i - -i s.wav -af loudnorm=I=-14:TP=-1.5 -ar 44100 -c:v libx264 -preset veryfast -crf 18 -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart tmp.mp4".split(),stdin=subprocess.PIPE)
        for i in range(N): p.stdin.write(draw(i).tobytes())
        p.stdin.close();assert p.wait()==0;os.rename("tmp.mp4","MindMonkey_Short_1_Banana.mp4")
