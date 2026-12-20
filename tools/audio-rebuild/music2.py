"""Music bed, style of sample 4 (112 bpm, D major), with section variation for long films."""
import numpy as np
from scipy.signal import lfilter, fftconvolve
sr=48000
def midi(n): return 440*2**((n-69)/12)
def lp(x,fc):
    a=np.exp(-2*np.pi*fc/sr); return lfilter([1-a],[1,-a],x)
def hp(x,fc): return x-lp(x,fc)
def env(n,a,d,s,r,sus):
    a_=int(a*sr);d_=int(d*sr);r_=int(r*sr);s_=max(int(sus*sr)-a_-d_,0)
    e=np.concatenate([np.linspace(0,1,a_,False),np.linspace(1,s,d_,False),np.full(s_,s),np.linspace(s,0,r_)])
    return np.pad(e,(0,max(0,n-len(e))))[:n]
def saw(f,n,det):
    t=np.arange(n)/sr; return sum(2*((t*f*(1+d))%1)-1 for d in (-det,0,det))/3
def tri_harm(f,n):
    t=np.arange(n)/sr; return np.sin(2*np.pi*f*t)+0.35*np.sin(4*np.pi*f*t)+0.12*np.sin(6*np.pi*f*t)
PROGS=[([[62,66,69],[61,64,69],[62,66,71],[62,67,71]],[38,45,47,43]),   # D A Bm G
       ([[62,66,71],[62,67,71],[62,66,69],[61,64,69]],[47,43,38,45]),   # Bm G D A
       ([[62,67,71],[62,66,69],[61,64,69],[62,66,71]],[43,38,45,47])]   # G D A Bm
# arrangement per 8-bar section: (drums, bass, arp, pad)
ARR=[('full',1,1,1),('full',1,1,1),('light',1,1,1),('full',1,1,1),('none',0,1,1),('full',1,1,1),('light',1,1,1),('full',1,1,1)]
def build(dur,bpm=112,seed=1):
    rng=np.random.default_rng(seed)
    beat=60/bpm; bar=4*beat; N=int(dur*sr)
    out=np.zeros((N+int(3*sr),2),np.float32)
    kl=int(0.35*sr); t=np.arange(kl)/sr
    kick=np.sin(2*np.pi*np.cumsum(50+90*np.exp(-t*30))/sr)*np.exp(-t*9)+0.3*np.exp(-t*200)*np.sin(2*np.pi*1500*t)
    hl=int(0.045*sr); hat=hp(rng.standard_normal(hl),7000)*np.exp(-np.arange(hl)/sr*90)
    cl=int(0.18*sr); clap=hp(lp(rng.standard_normal(cl),2500),900)*np.exp(-np.arange(cl)/sr*28)
    irs=[]
    for s in (3,4):
        ir=np.random.default_rng(s).standard_normal(int(1.2*sr))*np.exp(-np.arange(int(1.2*sr))/sr*5); ir=lp(ir,4000); irs.append(ir/np.sqrt(np.sum(ir**2)))
    nsec=int(np.ceil(dur/(8*bar)))
    pad_cache={}
    for sec in range(nsec):
        drums,bass_on,arp_on,pad_on=ARR[sec%len(ARR)]
        if sec==0: drums='light'
        chords,roots=PROGS[(sec//2)%len(PROGS)]
        SN=int(8*bar*sr)+int(1.5*sr); L=np.zeros(SN); R=np.zeros(SN); duck=np.ones(SN)
        def add(x,pos,g,pan=0.):
            i=int(pos*sr); n=min(len(x),SN-i)
            if n>0: L[i:i+n]+=x[:n]*g*(1-pan); R[i:i+n]+=x[:n]*g*(1+pan)
        for b in range(8):
            c=chords[b%4]; r=roots[b%4]; t0=b*bar; n=int(bar*sr)
            if pad_on:
                key=tuple(c)
                if key not in pad_cache:
                    p=sum(saw(midi(m),n,0.004) for m in c); pad_cache[key]=lp(lp(p,1100),3000)*env(n,0.08,0.2,0.8,0.15,bar)
                add(pad_cache[key],t0,0.07,-0.2); add(pad_cache[key],t0+0.012,0.07,0.2)
            if arp_on:
                pattern=[0,1,2,1,2,0,2,1]
                for k in range(8):
                    note=(c+[c[0]+12])[pattern[k]]+12; nn=int(0.4*sr)
                    add(tri_harm(midi(note),nn)*np.exp(-np.arange(nn)/sr*9),t0+k*bar/8,0.10,0.35 if k%2 else -0.35)
            if bass_on:
                for k in range(8):
                    nn=int(beat/2*sr*0.9); tt=np.arange(nn)/sr
                    x=np.tanh(1.6*(np.sin(2*np.pi*midi(r)*tt)+0.3*np.sin(4*np.pi*midi(r)*tt)))
                    add(lp(x,600)*env(nn,0.005,0.08,0.7,0.03,beat/2*0.9),t0+k*beat/2,0.22 if k%2==0 else 0.15)
            if drums!='none':
                for q in range(4):
                    tb=t0+q*beat
                    if drums=='full':
                        if q in (0,2):
                            add(kick,tb,0.55); i=int(tb*sr); w=int(0.25*sr)
                            duck[i:i+w]=np.minimum(duck[i:i+w],0.55+0.45*np.linspace(0,1,w))
                        if q==3: add(kick,tb+beat/2,0.35)
                        if q in (1,3): add(clap,tb,0.22,0.05)
                for k in range(8):
                    if k%2==0: continue
                    add(hat,t0+k*bar/8,0.06,0.3)
        L*=0.75+0.25*duck; R*=0.75+0.25*duck
        L=L+0.18*fftconvolve(L,irs[0])[:SN]; R=R+0.18*fftconvolve(R,irs[1])[:SN]
        i=int(sec*8*bar*sr); n=min(SN,len(out)-i)
        out[i:i+n,0]+=L[:n]; out[i:i+n,1]+=R[:n]
    out=out[:N]
    return out
