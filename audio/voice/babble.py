# Whisper-babble v2: unintelligible English-like murmur between a whisper and quiet speech.
# Source-filter synthesis with time-varying formants (frame overlap-add), English-like phonotactics,
# stress-timed rhythm, phrase intonation, and per-character timbre. Fully procedural: nothing to license.
#   python3 -I babble.py           -> demo/*.wav, demo/ALL_listen.wav, bank/*.wav
#   import babble; babble.line("helen", "Text of the line")   -> float32 @ 22050 Hz (same text -> same sound)
import numpy as np, wave, os, math, zlib
SR=22050; HOP=64; N=512
SPEED=2.15     # global tempo (user: about twice as fast as v2)
BLEEP_HZ=1000; BLEEP_LV=0.32
HERE=os.path.dirname(os.path.abspath(__file__))
# ---------------- phone inventory (adult male formant targets, scaled per voice) ----------------
VOW={"i":[(280,2250,2900)],"I":[(400,1900,2550)],"eI":[(480,1950,2600),(330,2200,2800)],"E":[(560,1780,2500)],
     "ae":[(690,1660,2450)],"a":[(750,1150,2500)],"aI":[(740,1180,2500),(380,2050,2700)],"aU":[(740,1180,2500),(400,900,2300)],
     "O":[(600,900,2450)],"oU":[(540,960,2400),(370,830,2300)],"U":[(450,1050,2250)],"u":[(310,900,2250)],
     "V":[(640,1200,2450)],"3":[(480,1350,1700)],"OI":[(560,880,2400),(380,2000,2700)],"Ir":[(400,1850,2500),(480,1350,1750)]}
STRESSED=list(VOW); SW=np.array([5,6,3,6,5,5,3,2,3,3,2,2,5,3,1,1],float); SW/=SW.sum()
UNSTR=["@","@","@","I","I","i","oU","3"]
VOW["@"]=[(500,1450,2450)]
# consonants: kind, locus F2, fric centre, fric bw, level, voiced, dur (s)
C={"p":("stop",800,1000,1500,.45,0,.065),"b":("stop",800,900,1300,.30,1,.055),"t":("stop",1800,4200,3000,.60,0,.060),
   "d":("stop",1700,3800,2600,.40,1,.050),"k":("stop",2000,2200,1200,.55,0,.065),"g":("stop",1900,2000,1100,.38,1,.055),
   "ch":("aff",2000,3200,1800,.60,0,.10),"j":("aff",2000,3000,1800,.40,1,.09),
   "s":("fric",1700,6300,3000,.55,0,.10),"z":("fric",1700,5800,3000,.32,1,.08),"sh":("fric",1900,3200,1600,.60,0,.10),
   "f":("fric",1100,5000,6000,.22,0,.08),"v":("fric",1100,4500,6000,.15,1,.06),"th":("fric",1500,5600,6000,.14,0,.07),
   "h":("asp",0,0,0,.40,0,.06),
   "m":("nas",(250,1100,2200),0,0,.28,1,.07),"n":("nas",(250,1600,2500),0,0,.28,1,.06),"ng":("nas",(260,2000,2600),0,0,.25,1,.07),
   "l":("liq",(360,1100,2700),0,0,.42,1,.055),"r":("liq",(420,1250,1600),0,0,.40,1,.055),
   "w":("liq",(300,700,2200),0,0,.35,1,.045),"y":("liq",(280,2200,2900),0,0,.35,1,.045)}
ON1=["p","b","t","d","k","g","ch","j","s","z","sh","f","v","th","h","m","n","l","r","w","y"]
ONW=np.array([4,4,6,5,5,3,1.5,1.5,5,1,2,4,2,3,4,5,5,5,5,4,1.5]); ONW/=ONW.sum()
CLUST=[["s","t"],["s","p"],["s","k"],["p","l"],["b","l"],["k","l"],["g","l"],["f","l"],["p","r"],["b","r"],["t","r"],["d","r"],
       ["k","r"],["g","r"],["f","r"],["th","r"],["s","l"],["s","w"],["t","w"],["k","w"],["s","n"],["s","m"]]
CODA=[["t"],["d"],["s"],["z"],["n"],["m"],["l"],["r"],["k"],["ng"],["s","t"],["n","t"],["n","d"],["k","s"],["t","s"],
      ["l","t"],["r","t"],["r","k"],["r","d"],["n","s"],["m","p"],["f","t"],["l","d"],["sh"],["v"],["th"],["p"]]
# ---------------- voices ----------------
# f0: Hz; rng: pitch range (semitones of accents); fs: vocal-tract scale; tilt: spectral darkness (higher=darker);
# v: voicing 0..1 (0=whisper); breath; rate: tempo multiplier; nasal: 0..1; creak: phrase-end fry 0..1; trem: tremor depth;
# sib: sibilance level; bw: formant bandwidth scale (wider=muffled); jit: pitch roughness
VOICE={
 "producer":dict(f0=112,rng=3.0,fs=0.88,tilt=1.15,v=0.30,breath=.30,rate=1.00,nasal=0.0,creak=0.25,trem=0.0,sib=0.8,bw=1.0,jit=.012),
 "pete":    dict(f0=92, rng=1.8,fs=0.84,tilt=1.35,v=0.40,breath=.22,rate=0.92,nasal=0.1,creak=0.55,trem=0.0,sib=0.6,bw=1.35,jit=.030),
 "rose":    dict(f0=218,rng=5.5,fs=1.20,tilt=0.80,v=0.34,breath=.25,rate=1.14,nasal=0.0,creak=0.0, trem=0.0,sib=1.25,bw=0.9,jit=.010),
 "lily":    dict(f0=248,rng=4.0,fs=1.27,tilt=0.95,v=0.14,breath=.55,rate=0.86,nasal=0.0,creak=0.0, trem=0.012,sib=0.9,bw=1.15,jit=.008),
 "dana":    dict(f0=200,rng=4.0,fs=1.16,tilt=0.90,v=0.34,breath=.22,rate=1.12,nasal=0.6,creak=0.1, trem=0.0,sib=1.0,bw=1.0,jit=.012),
 "okafor":  dict(f0=176,rng=6.5,fs=1.10,tilt=1.05,v=0.40,breath=.22,rate=0.84,nasal=0.1,creak=0.1, trem=0.030,sib=0.9,bw=1.1,jit=.018),
 "helen":   dict(f0=166,rng=1.6,fs=1.13,tilt=1.10,v=0.42,breath=.18,rate=0.82,nasal=0.0,creak=0.6, trem=0.0,sib=1.1,bw=0.95,jit=.010),
}
# ---------------- text -> phones ----------------
def word_syllables(w):
    n=sum(1 for i,c in enumerate(w.lower()) if c in "aeiouy" and (i==0 or w.lower()[i-1] not in "aeiouy"))
    return max(1,min(4,n))
def build_word(rng,nsyl):
    stress=0 if nsyl<3 or rng.random()<.6 else 1
    out=[]
    for si in range(nsyl):
        st= si==stress
        r=rng.random()
        if si==0 and r<0.18: on=[]
        elif r<0.30 and st: on=list(CLUST[rng.integers(len(CLUST))])
        else: on=[ON1[rng.choice(len(ON1),p=ONW)]]
        v=STRESSED[rng.choice(len(STRESSED),p=SW)] if st else UNSTR[rng.integers(len(UNSTR))]
        cd=[]
        if si==nsyl-1: 
            if rng.random()<0.62: cd=list(CODA[rng.integers(len(CODA))])
        elif rng.random()<0.25: cd=list(CODA[rng.integers(10)])
        out.append(dict(on=on,v=v,cd=cd,stress=st))
    return out
# ---------------- utterance plan -> parameter tracks ----------------
def plan(text,P,rng):
    toks=text.split(); phrases=[]; cur=[]
    for t in toks:
        cur.append(t)
        if t[-1] in ",;:.!?—-" or len(cur)>9:
            phrases.append((cur,t[-1])); cur=[]
    if cur: phrases.append((cur,"."))
    segs=[]  # each: dict(dur, F0s(list of formant triples), kind, amps..., stress, phrase info)
    for pi,(ws,end) in enumerate(phrases):
        drift=rng.uniform(.92,1.08)
        sylls=[]
        for w in ws:
            if "[censor]" in w:
                clean=w.replace("[censor]","").replace("[/censor]","")
                sylls.append(("bleep",max(1,word_syllables(clean) if clean.isascii() else len(clean.strip(",.!?;:")))))
                continue
            sylls+= [(s,len(sylls)) for s in build_word(rng,word_syllables(w))]; sylls.append(("gap",0)) if rng.random()<0.12 else None
        nS=sum(1 for s in sylls if s[0] not in("gap","bleep")); k=0
        for s,_ in sylls:
            if s=="gap": segs.append(dict(kind="sil",dur=rng.uniform(.03,.08)/SPEED)); continue
            if s=="bleep": segs.append(dict(kind="bleep",dur=(0.10+0.14*_)/SPEED*1.3+0.05)); continue
            k+=1; final=k>=nS-1
            tempo=P["rate"]*SPEED*drift*rng.uniform(.9,1.1)
            vd=(rng.uniform(.13,.19) if s["stress"] else rng.uniform(.055,.085))/tempo
            if final: vd*=1.55
            for c in s["on"]: segs.append(dict(kind="C",ph=c,dur=C[c][6]/(tempo**0.7)*rng.uniform(.85,1.15),stress=s["stress"]))
            segs.append(dict(kind="V",ph=s["v"],dur=vd,stress=s["stress"],final=final,pi=pi,end=end))
            for c in s["cd"]: segs.append(dict(kind="C",ph=c,dur=C[c][6]/(tempo**0.7)*rng.uniform(.8,1.1)*(1.2 if final else 1),stress=False))
        segs.append(dict(kind="sil",dur={",":.20,";":.25,":":.25,".":.42,"!":.42,"?":.45}.get(end,.16)*rng.uniform(.8,1.25)/SPEED**0.6,pend=end))
    return segs
def tracks(segs,P,rng):
    nF=int(sum(s["dur"] for s in segs)*SR/HOP)+4
    F=np.zeros((nF,3)); AV=np.zeros(nF); AN=np.zeros(nF); AF=np.zeros(nF); FC=np.full(nF,4000.); FB=np.full(nF,3000.)
    NAS=np.zeros(nF); F0=np.zeros(nF); STR=np.zeros(nF); CRK=np.zeros(nF)
    t=0.0; lastF=np.array([500,1450,2450.]); fs=P["fs"]; BL=[]
    # vowel formant of the next vowel (for consonant loci)
    nextV=[None]*len(segs); nv=None
    for i in range(len(segs)-1,-1,-1):
        if segs[i]["kind"]=="V": nv=VOW[segs[i]["ph"]][0]
        nextV[i]=nv
    for i,s in enumerate(segs):
        a=int(t*SR/HOP); b=max(a+1,int((t+s["dur"])*SR/HOP)); t+=s["dur"]; n=b-a
        if s["kind"] in("sil","bleep"):
            F[a:b]=lastF
            if s["kind"]=="bleep": BL.append((a*HOP/SR,b*HOP/SR))
            continue
        if s["kind"]=="V":
            tg=VOW[s["ph"]]; jit=rng.uniform(.94,1.06,3)
            if len(tg)==1: tr=np.tile(np.array(tg[0])*jit,(n,1))
            else: tr=np.linspace(np.array(tg[0])*jit,np.array(tg[1])*jit,n)
            F[a:b]=tr*fs; lastF=F[b-1]
            amp=1.0 if s["stress"] else 0.62
            env=np.sin(np.linspace(0.15,math.pi-0.25,n))**0.35
            vv=P["v"]*(0.55 if s.get("final") else 1.0)*(1.0 if s["stress"] else 0.8)
            AV[a:b]=amp*vv*env; AN[a:b]=amp*(1-vv)*env*0.95+P["breath"]*0.25*env
            STR[a:b]=1 if s["stress"] else 0
            if s.get("final") and P["creak"]>0: CRK[a+n//3:b]=P["creak"]
            continue
        kind,loc,fc,fb,lvl,vcd,_=C[s["ph"]]; nvF=np.array(nextV[i] or (500,1450,2450.))
        if kind in("nas","liq"):
            F[a:b]=np.array(loc)*fs; AV[a:b]=lvl*P["v"]*1.2; AN[a:b]=lvl*(1-P["v"])*0.6
            if kind=="nas": NAS[a:b]=1
        else:
            F[a:b]=np.array([300,loc if loc else nvF[1],2500.])*fs if kind!="asp" else nvF*fs
            if kind=="stop":
                cl=int(n*0.6); AV[a:a+cl]=0.08*vcd*P["v"]
                bu=b-a-cl; AF[a+cl:b]=lvl*P["sib"]*np.exp(-np.arange(bu)/max(1,bu*0.35)); AN[a+cl:b]=(0 if vcd else 0.35)*np.linspace(1,.4,bu)
            elif kind=="aff":
                cl=int(n*0.35); AF[a+cl:b]=lvl*P["sib"]*np.sin(np.linspace(0,math.pi,b-a-cl))**.5
            elif kind=="fric":
                AF[a:b]=lvl*P["sib"]*np.sin(np.linspace(0,math.pi,n))**.6; AV[a:b]=0.12*vcd*P["v"]
            elif kind=="asp":
                AN[a:b]=lvl*np.sin(np.linspace(0,math.pi,n))**.5
            FC[a:b]=fc*fs**0.5*rng.uniform(.92,1.08); FB[a:b]=fb
    # coarticulation: smooth formants (~28 ms) and amplitudes (~7 ms)
    def sm(x,w):
        k=np.hanning(w); k/=k.sum()
        if x.ndim==1: return np.convolve(np.pad(x,w,mode='edge'),k,'same')[w:-w]
        return np.stack([sm(x[:,j],w) for j in range(x.shape[1])],1)
    F=sm(F,int(.028*SR/HOP)|1); AV=sm(AV,5); AN=sm(AN,5); AF=sm(AF,3); NAS=sm(NAS,7); CRK=sm(CRK,15)
    # ---- intonation: declination per phrase, pitch accents on stressed vowels, boundary tones
    semis=np.zeros(nF); t=0.0; pstart=0
    for s in segs:
        a=int(t*SR/HOP); b=max(a+1,int((t+s["dur"])*SR/HOP)); t+=s["dur"]
        if s["kind"]=="V" and s["stress"] and rng.random()<0.7:
            c=(a+b)//2; w=max(4,(b-a)); h=P["rng"]*rng.uniform(.35,1.0)
            semis+=h*np.exp(-0.5*((np.arange(nF)-c)/w)**2)
        if s["kind"]=="sil" and "pend" in s:
            seg=slice(pstart,a); L=a-pstart
            if L>2:
                semis[seg]+=np.linspace(1.2,-1.6,L)*P["rng"]*0.45        # declination
                tail=slice(max(pstart,a-int(.25*SR/HOP)),a); Lt=tail.stop-tail.start
                if s["pend"]=="?": semis[tail]+=np.linspace(0,P["rng"]*1.3+2,Lt)
                elif s["pend"] in ",;:": semis[tail]+=np.linspace(0,P["rng"]*0.5,Lt)
                else: semis[tail]-=np.linspace(0,P["rng"]*0.6+1,Lt)
            pstart=b
    semis=sm(semis,9)
    F0=P["f0"]*2**(semis/12)*(1+P["trem"]*np.sin(2*math.pi*5.2*np.arange(nF)*HOP/SR))
    F0*=1-0.35*CRK
    return dict(F=F,AV=AV,AN=AN,AF=AF,FC=FC,FB=FB,NAS=NAS,F0=F0,CRK=CRK,n=nF,BL=BL)
# ---------------- synthesis ----------------
fr=np.fft.rfftfreq(N,1/SR)
def env_formant(Fk,P,nas):
    g=np.ones_like(fr); bws=np.array([80,110,160])*P["bw"]
    for k in range(3):
        f=Fk[k]; B=bws[k]*(1+0.5*(k==0)*nas)
        g*=f*f/np.sqrt((f*f-fr*fr)**2+(B*fr)**2+1e-9)
    f4=3400*P["fs"]; g*=f4*f4/np.sqrt((f4*f4-fr*fr)**2+(200*fr)**2+1e-9)
    if nas>0: g*=1-0.85*nas*np.exp(-((fr-(900 if P["fs"]<1 else 1100))/180)**2); g*=1+1.5*nas*np.exp(-((fr-260)/90)**2)
    g*=(1+(fr/700)**2)**(-0.5*P["tilt"])
    g*=fr>70
    return g/np.sqrt((g*g).mean()+1e-12)
def synth(T,P,rng):
    nS=T["n"]*HOP+N
    f0s=np.interp(np.arange(nS),np.arange(T["n"])*HOP,T["F0"])
    f0s*=1+P["jit"]*np.convolve(rng.standard_normal(nS),np.ones(200)/200,'same')*14
    crk=np.interp(np.arange(nS),np.arange(T["n"])*HOP,T["CRK"])
    ph=np.cumsum(f0s/SR); idx=np.nonzero(np.diff(np.floor(ph))>0)[0]
    src=np.zeros(nS); amps=1-np.clip(crk[idx],0,1)*rng.random(len(idx))*0.9   # fry: irregular, dropping pulses
    src[idx]=amps*(1+0.08*rng.standard_normal(len(idx)))
    k=np.arange(48); kern=(k/6.0)*np.exp(-k/6.0); src=np.convolve(src,kern)[:nS]
    src/=np.sqrt((src**2).mean())+1e-9
    noi=rng.standard_normal(nS); fric=rng.standard_normal(nS)
    out=np.zeros(nS); win=np.hanning(N); wsum=np.zeros(nS)
    for i in range(T["n"]):
        a=i*HOP; seg=slice(a,a+N)
        if T["AV"][i]+T["AN"][i]+T["AF"][i]<1e-4: wsum[seg]+=win; continue
        E=env_formant(T["F"][i],P,T["NAS"][i])
        S=np.fft.rfft(src[seg]*win)*E*T["AV"][i]*1.6+np.fft.rfft(noi[seg]*win)*E*T["AN"][i]
        if T["AF"][i]>1e-4:
            fe=1/(1+((fr-T["FC"][i])/T["FB"][i])**2)*(fr>1200); fe/=np.sqrt((fe*fe).mean())+1e-9
            S+=np.fft.rfft(fric[seg]*win)*fe*T["AF"][i]*0.9
        out[seg]+=np.fft.irfft(S,N)*win; wsum[seg]+=win*win
    out/=np.maximum(wsum,1e-3)*0+1.5
    return out
def room(x,rng):
    L=int(.32*SR); ir=np.exp(-np.arange(L)/(.06*SR))*np.random.default_rng(1).standard_normal(L)*0.05; ir[0]=1
    y=np.convolve(x,ir)[:len(x)]
    return y
def line(who,text,seed=None):
    P=VOICE[who]; seed=zlib.crc32((who+"|"+text).encode()) if seed is None else seed; rng=np.random.default_rng(seed)
    T=tracks(plan(text,P,rng),P,rng); s=synth(T,P,rng)
    s=s/(np.abs(s).max()+1e-9)*0.7
    for a,b in T["BL"]:                       # broadcast bleep over censored words
        i0,i1=int(a*SR),min(len(s),int(b*SR)); n=i1-i0
        if n<=0: continue
        e=np.ones(n); f=min(n//2,int(.006*SR)); e[:f]=np.linspace(0,1,f); e[n-f:]=np.linspace(1,0,f)
        s[i0:i1]=BLEEP_LV*np.sin(2*math.pi*BLEEP_HZ*np.arange(n)/SR)*e
    s=room(s,rng); s=s/(np.abs(s).max()+1e-9)*0.7
    return s.astype(np.float32)
def save(path,s):
    a=(np.clip(s,-1,1)*32767).astype(np.int16)
    with wave.open(path,"wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(a.tobytes())
DEMO={"producer":"Friday night. The key sticks. Somebody oiled this lock not long ago, and I'd like to know who.",
      "rose":"If you're hearing this, I didn't get out. Check the attic. The tin, not the box. And don't trust the paper.",
      "pete":"Since you'll dig it up anyway: I slept with her. That [censor]fucking[/censor] week. She left with the story she wanted.",
      "lily":"She said it was the bus. It was always the bus. Why would she lie about a bus?",
      "dana":"Tape one, October ninety-six. The house is cold, the lawyer is warm, and nobody wants to talk.",
      "okafor":"I knew those girls. Rose wasn't pregnant. Rose was angry, and angry girls get called worse.",
      "helen":"You've been in my house all weekend. Sit down, you little [censor]shit[/censor]. We'll tell it properly, and then you'll leave."}
if __name__=="__main__":
    os.makedirs(f"{HERE}/demo",exist_ok=True); os.makedirs(f"{HERE}/bank",exist_ok=True)
    allw=[]
    for who in ["producer","rose","pete","lily","dana","okafor","helen"]:
        s=line(who,DEMO[who]); save(f"{HERE}/demo/{who}.wav",s); allw+=[s,np.zeros(int(.7*SR),np.float32)]
        for i in range(16):
            b=line(who,f"word{i}",seed=1000+i)
            save(f"{HERE}/bank/{who}_{i:02d}.wav",b)
    save(f"{HERE}/demo/ALL_listen.wav",np.concatenate(allw)); print("done")
