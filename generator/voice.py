import hashlib,os,numpy as np,soundfile as sf
from scipy.signal import resample
D='/home/claude/voice';_k=None;SR=44100
def say(text,speed=1.0,pitch=1.12,voice='bm_fable'):
    global _k
    p=f"{D}/cache/{hashlib.md5(f'{text}|{speed}|{pitch}|{voice}'.encode()).hexdigest()}.npy";os.makedirs(D+'/cache',exist_ok=True)
    if os.path.exists(p):return np.load(p)
    if _k is None:
        from kokoro_onnx import Kokoro;_k=Kokoro(D+'/kokoro-v1.0.onnx',D+'/voices-v1.0.bin')
    a,sr=_k.create(text,voice=voice,speed=speed*1.06/pitch,lang='en-gb');i=np.where(np.abs(a)>.012)[0];a=a[max(0,i[0]-400):i[-1]+1500]
    a=resample(a,int(len(a)*SR/sr/pitch)).astype(np.float32);a*=.17/np.sqrt(np.mean(a[np.abs(a)>.02]**2));np.save(p,a);return a
class Track:
    "voice lines on a clock; .talk(t) gives how open the mouth is"
    def __init__(s): s.L=[];s.now=0.
    def say(s,text,gap=.18,at=None,speed=1.0):
        a=say(text,speed);t=s.now if at is None else at;s.L.append((t,a));s.now=t+len(a)/SR+gap;return t
    def wait(s,d): s.now+=d;return s.now
    def end(s): return max(t+len(a)/SR for t,a in s.L)
    def env(s,D):
        e=np.zeros(int(D*30)+60)
        for t,a in s.L:
            for i in range(int(len(a)/SR*30)):
                q=a[int(i*SR/30):int((i+1)*SR/30)];j=int(t*30)+i
                if j<len(e):e[j]=max(e[j],min(1,float(np.sqrt(np.mean(q**2)))*5))
        return e
    def mix(s,m,duck=.33):
        n=len(m);v=np.zeros(n)
        for t,a in s.L: i=int(t*SR);k=min(len(a),n-i);v[i:i+k]+=a[:k]
        k=int(.12*SR);g=np.convolve((np.abs(v)>.01).astype(np.float32),np.ones(k)/k,'same');g=np.clip(g*2.5,0,1)
        return np.tanh((m*(.55-(.55-.55*duck)*g)+v*1.9)*1.0)
