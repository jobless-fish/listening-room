# Whisper-babble voice generator: unintelligible English-like speech, between a whisper and a low murmur.
# Fully procedural (noise + faint glottal pulses through vowel formant filters). No samples, no licences.
# Usage: python3 -I babble.py            -> demo lines + syllable banks for every preset
#        import babble; babble.line("rose","Text of the line", seed) -> float32 array (22050 Hz)
import numpy as np, wave, os, random, math, zlib, sys
SR=22050
HERE=os.path.dirname(os.path.abspath(__file__))
# vowel formants (F1,F2,F3) of an adult male voice; scaled per character
V={"i":(270,2290,3010),"I":(390,1990,2550),"e":(530,1840,2480),"ae":(660,1720,2410),"a":(730,1090,2440),
   "o":(570,840,2410),"u":(300,870,2240),"U":(440,1020,2240),"@":(500,1500,2500),"er":(490,1350,1690)}
VOW=list(V); VW=[3,4,3,4,4,3,2,2,6,2]          # schwa-heavy like English
# consonants: (kind, centre Hz, bandwidth, dur s, level)
C={"s":("fric",6200,3500,.09,.55),"sh":("fric",3000,1800,.09,.6),"f":("fric",5000,6000,.07,.25),"th":("fric",6000,6000,.06,.18),
   "h":("asp",0,0,.06,.35),"t":("stop",4500,4000,.025,.7),"k":("stop",2200,1500,.03,.6),"p":("stop",1200,2000,.02,.5),
   "ch":("stop",3200,2200,.06,.6),"m":("nas",250,300,.06,.35),"n":("nas",280,350,.06,.35),"l":("liq",360,500,.05,.35),"r":("liq",450,600,.05,.35),"w":("liq",320,400,.04,.3)}
ON=list(C); ONW=[5,3,2,2,4,6,4,3,1,3,4,3,3,2]
CODA=["s","t","n","k","m","l","r","th","sh",None,None,None]
PRESET={ # f0 Hz, formant scale (vocal-tract size), voicing 0=whisper 1=voice, rate syll/s, breath noise, rasp
 # women: high pitch + small tract; men: low pitch + long tract. Voicing raised a little so pitch (and gender) carries.
 "rose":   dict(f0=225,fs=1.22,v=0.36,rate=8.2,breath=.25,rasp=0.0),
 "lily":   dict(f0=250,fs=1.28,v=0.26,rate=7.4,breath=.38,rasp=0.0),
 "helen":  dict(f0=195,fs=1.15,v=0.42,rate=6.8,breath=.20,rasp=0.04),
 "dana":   dict(f0=215,fs=1.19,v=0.36,rate=8.0,breath=.25,rasp=0.0),
 "okafor": dict(f0=185,fs=1.12,v=0.38,rate=7.0,breath=.22,rasp=0.06),
 "pete":   dict(f0=98, fs=0.84,v=0.40,rate=7.6,breath=.20,rasp=0.28),
 "producer":dict(f0=112,fs=0.88,v=0.34,rate=7.8,breath=.28,rasp=0.04),
}
def bandnoise(n,rng,shape):
    X=np.fft.rfft(rng.standard_normal(n)); f=np.fft.rfftfreq(n,1/SR); return np.fft.irfft(X*shape(f),n)
def formant_shape(F,fs,tilt=1.0):
    def sh(f):
        g=np.zeros_like(f)
        for k,(Fk,amp,bw) in enumerate(zip(F,(1.0,0.7,0.35),(90,120,170))):
            Fk*=fs; bw*=fs*1.6
            g+=amp/(1+((f-Fk)/bw)**2)
        return g*(1/(1+(f/3800)**2*tilt))*(f>90)
    return sh
def pulses(n,f0,rng,jit=0.02):
    out=np.zeros(n); t=0.0
    while t<n:
        i=int(t)
        if i<n: out[i]+=1
        t+=SR/(f0*(1+rng.normal(0,jit)))
    k=np.exp(-np.arange(60)/9.0); return np.convolve(out,k)[:n]   # soft glottal pulse
def env(n,a=0.15,r=0.35):
    e=np.ones(n); na=max(1,int(n*a)); nr=max(1,int(n*r))
    e[:na]=np.linspace(0,1,na)**1.5; e[-nr:]=np.linspace(1,0,nr)**1.3; return e
def vowel(dur,v,f0,P,rng,stress):
    n=int(dur*SR); vv=V[v]; sh=formant_shape(vv,P["fs"])
    wh=bandnoise(n,rng,sh); wh/=np.abs(wh).max()+1e-9
    X=np.fft.rfft(pulses(n,f0,rng)); f=np.fft.rfftfreq(n,1/SR)
    vo=np.fft.irfft(X*sh(f),n); vo/=np.abs(vo).max()+1e-9
    br=bandnoise(n,rng,lambda f:(f>1500)/(1+(f/7000)**2)); br/=np.abs(br).max()+1e-9
    s=(1-P["v"])*wh+P["v"]*vo+P["breath"]*0.18*br
    if P["rasp"]: s*=1+P["rasp"]*np.sign(np.sin(2*math.pi*np.arange(n)/SR*f0*0.5))*rng.random(n)
    return s*env(n)*(0.75+0.35*stress)
def cons(c,P,rng):
    kind,fc,bw,dur,lvl=C[c]; n=int(dur*SR*rng.uniform(.8,1.2))
    if kind in("fric","stop"):
        s=bandnoise(n,rng,lambda f:1/(1+((f-fc*P["fs"]**0.5)/bw)**2)); s/=np.abs(s).max()+1e-9
        e=env(n,.1,.5) if kind=="fric" else np.exp(-np.arange(n)/(n*0.25))
        if kind=="stop": s=np.concatenate([np.zeros(int(.02*SR)),s])  ; e=np.concatenate([np.zeros(int(.02*SR)),e])
        return s*e*lvl
    if kind=="asp":
        s=bandnoise(n,rng,formant_shape(V["@"],P["fs"])); return s/(np.abs(s).max()+1e-9)*env(n,.3,.3)*lvl
    s=bandnoise(n,rng,lambda f:1/(1+((f-fc*P["fs"])/bw)**2)); return s/(np.abs(s).max()+1e-9)*env(n,.3,.3)*lvl
def xcat(parts,ov=0.012):
    o=int(ov*SR); out=np.zeros(0)
    for p in parts:
        if len(out)>o and len(p)>o: out[-o:]+=p[:o]; out=np.concatenate([out,p[o:]])
        else: out=np.concatenate([out,p])
    return out
def syllable(P,rng,f0,stress,rate_mul=1.0):
    parts=[]
    if rng.random()<0.8: parts.append(cons(ON[rng.choice(len(ON),p=np.array(ONW)/sum(ONW))],P,rng))
    v=VOW[rng.choice(len(VOW),p=np.array(VW)/sum(VW))]
    dur=(1/P["rate"])*rate_mul*(0.55+0.5*stress)*rng.uniform(.8,1.15)
    parts.append(vowel(dur,v,f0,P,rng,stress))
    cd=CODA[rng.integers(len(CODA))]
    if cd: parts.append(cons(cd,P,rng)*0.8)
    return xcat(parts)
def line(who,text,seed=None):
    P=PRESET[who]; seed=zlib.crc32((who+text).encode()) if seed is None else seed; rng=np.random.default_rng(seed)
    words=text.split(); out=[]; nw=len(words)
    for wi,w in enumerate(words):
        ns=max(1,min(4,round(len([ch for ch in w.lower() if ch in"aeiouy"])*0.8)))
        prog=wi/max(1,nw-1)
        for si in range(ns):
            stress=1.0 if si==0 and rng.random()<0.6 else rng.uniform(0,.5)
            f0=P["f0"]*(1.08-0.16*prog)*(1+0.06*stress)*(1+rng.normal(0,.025))   # declination
            if w.endswith("?") and si==ns-1: f0*=1.22
            out.append(syllable(P,rng,f0,stress))
        gap=0.015
        if w[-1] in ",;:": gap=0.13
        elif w[-1] in ".!?": gap=0.26
        elif rng.random()<0.15: gap=0.05
        out.append(np.zeros(int(gap*SR)))
    s=np.concatenate(out)
    s=s/(np.abs(s).max()+1e-9)*0.55
    room=np.exp(-np.arange(int(.25*SR))/(.05*SR))*np.random.default_rng(1).standard_normal(int(.25*SR))*0.04   # small room
    s=s+np.convolve(s,room)[:len(s)]*0.6
    return (s/(np.abs(s).max()+1e-9)*0.6).astype(np.float32)
def save(path,s):
    a=(np.clip(s,-1,1)*32767).astype(np.int16)
    with wave.open(path,"wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(a.tobytes())
DEMO={"rose":"If you're hearing this, I didn't get out. Check the attic. The tin, not the box.",
      "lily":"She said it was the bus. It was always the bus. Why would she lie about a bus?",
      "helen":"You've been in my house all weekend. Sit down. Let's tell it properly.",
      "dana":"Tape one, October nineteen ninety-six. The house is cold and nobody wants to talk.",
      "pete":"Paperwork came from the family. I printed what I was given. That's the job.",
      "okafor":"I knew those girls. Rose wasn't pregnant. Rose was angry.",
      "producer":"Friday night. The key sticks. Somebody oiled this lock not long ago."}
if __name__=="__main__":
    os.makedirs(f"{HERE}/demo",exist_ok=True); os.makedirs(f"{HERE}/bank",exist_ok=True)
    for who,t in DEMO.items():
        save(f"{HERE}/demo/{who}.wav",line(who,t))
        P=PRESET[who]; rng=np.random.default_rng(7)
        for i in range(16):
            s=syllable(P,rng,P["f0"]*rng.uniform(.95,1.08),rng.uniform(.3,1)); s=s/(np.abs(s).max()+1e-9)*0.6
            save(f"{HERE}/bank/{who}_{i:02d}.wav",s.astype(np.float32))
    print("done")
