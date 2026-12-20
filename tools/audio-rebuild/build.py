"""Rebuild a film's audio: new enthusiastic voice (Kokoro) at caption start times + new music bed.
usage: build.py film.mp4 captions.vtt out.mp4 out.vtt"""
import sys,os,re,json,hashlib,subprocess,numpy as np,soundfile as sf
from scipy.signal import resample_poly, lfilter
sys.path.insert(0,'/tmp/work'); from vtt import parse; import music2
mp4,vtt,outmp4,outvtt=sys.argv[1:5]
SPEED=float(os.environ.get('SPEED','1.08')); sr=48000; BUMP=2.5
VOICES={'Product specialist':'am_michael'}
CACHE='/tmp/work/tts'; os.makedirs(CACHE,exist_ok=True)
_k=None
def tts(text,voice):
    global _k
    h=hashlib.md5(f'{text}|{voice}|{SPEED}'.encode()).hexdigest(); p=f'{CACHE}/{h}.wav'
    if not os.path.exists(p):
        if _k is None:
            from kokoro_onnx import Kokoro; _k=Kokoro('/tmp/kok/kokoro-v1.0.onnx','/tmp/kok/voices-v1.0.bin')
        a,s=_k.create(text,voice=voice,speed=SPEED,lang='en-us'); sf.write(p+'.tmp.wav',a,s); os.replace(p+'.tmp.wav',p)
    a,s=sf.read(p); return resample_poly(a,2,1)
def enth(text,first,last):
    # a touch more enthusiasm: exclamation on the opening and closing lines
    if (first or last) and text.endswith('.'): text=text[:-1]+'!'
    return text
cues=parse(vtt)
D=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',mp4]))
N=int(D*sr); end=N-int(BUMP*sr)
voice=np.zeros(N); report=[]
groups=[]
for i,c in enumerate(cues):
    if groups and cues[i-1]['text'][-1] not in '.!?:' and c['s']-cues[i-1]['e']<0.3 and c['spk']==cues[i-1]['spk']: groups[-1].append(i)
    else: groups.append([i])
prev_end=0
for gi,g in enumerate(groups):
    c=cues[g[0]]; v=VOICES.get(c['spk'],'af_heart')
    text=' '.join(cues[j]['text'] for j in g)
    a=tts(enth(text,gi==0,gi==len(groups)-1),v)
    nz=np.where(np.abs(a)>0.003)[0]; a=a[max(0,nz[0]-480):nz[-1]+2400] if len(nz) else a
    st=max(int(c['s']*sr),prev_end+int(0.12*sr))
    if st>int(c['s']*sr)+1: report.append(f"SHIFT cue {g[0]} at {c['s']:.2f} by {(st/sr-c['s']):.2f}s")
    c0=st/sr; prev_end=st+len(a)
    if prev_end>end: report.append(f"OVER BUMPER cue {g[0]}")
    voice[st:st+len(a)]+=a[:max(0,N-st)]
    T=len(a)/sr; tot=sum(len(cues[j]['text']) for j in g); cum=0
    for j in g:
        cues[j]['new_s']=c0+T*cum/tot; cum+=len(cues[j]['text']); cues[j]['new_e']=c0+T*cum/tot
if os.environ.get('ONLYTTS'): sys.exit(0)
voice*=2.04*10**(-6.5/20)
# music
m=music2.build(end/sr).astype(np.float64)
e=lfilter([1-np.exp(-1/(0.15*sr))],[1,-np.exp(-1/(0.15*sr))],np.abs(voice))
g=10**(-4*np.clip(e/0.01,0,1)/20)
m=m/np.sqrt(np.mean(m.mean(1)**2))*10**(-27/20)
fi=int(0.8*sr); fo=int(2.0*sr); m[:fi]*=np.linspace(0,1,fi)[:,None]; m[-fo:]*=np.linspace(1,0,fo)[:,None]
mix=np.zeros((N,2)); mix[:end]=m*g[:end,None]; mix+=voice[:,None]
tmp='/tmp/work/'+os.path.basename(outmp4)
sf.write(tmp+'.mix.wav',mix[:end].astype(np.float32),sr,subtype='FLOAT')
lufs=lambda f: float(re.findall(r'I:\s+(-?[\d.]+) LUFS',subprocess.run(['ffmpeg','-nostats','-i',f,'-map','0:a','-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr)[-1])
subprocess.run(['ffmpeg','-v','error','-y','-ss','0','-t',f'{end/sr}','-i',mp4,'-vn','-ac','2','-ar','48000','-c:a','pcm_f32le',tmp+'.orig.wav'])
gain=10**((lufs(tmp+'.orig.wav')-lufs(tmp+'.mix.wav'))/20)
mix[:end]*=gain
orig_all,_=sf.read_file=None,None
subprocess.run(['ffmpeg','-v','error','-y','-i',mp4,'-vn','-ac','2','-ar','48000','-c:a','pcm_f32le',tmp+'.full.wav'])
o,_=sf.read(tmp+'.full.wav'); o=o[:N]
mix[end:]=o[end:end+N-end] if len(o)>=N else 0
xf=int(0.05*sr); mix[end:end+xf]=mix[end:end+xf]*np.linspace(1,1,xf)[:,None]
pk=np.max(np.abs(mix)); report.append(f'gain {20*np.log10(gain):.1f} dB, peak {pk:.2f}')
sf.write(tmp+'.final.wav',mix.astype(np.float32),sr,subtype='FLOAT')
vsize=int(subprocess.check_output(['ffprobe','-v','error','-select_streams','v','-show_entries','stream=bit_rate','-of','csv=p=0',mp4]))*D/8
br=int(min(320, (96.0e6-vsize)*8/D/1000*0.97)); br=br//16*16
subprocess.run(['ffmpeg','-v','error','-y','-i',mp4,'-i',tmp+'.final.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a',f'{br}k','-aac_pns','0','-af','alimiter=limit=0.97:level=false','-map_metadata','0','-movflags','+faststart',outmp4],check=True)
report.append(f'audio {br}k, size {os.path.getsize(outmp4)/1e6:.1f} MB')
# captions: same start, new end
txt=open(vtt,encoding='utf-8').read()
def fmt(t): h=int(t//3600); mm=int(t%3600//60); s=t%60; return f'{h:02d}:{mm:02d}:{s:06.3f}'
for c in cues:
    old=re.search(r'(\d+:\d+:\d+\.\d+)\s+-->\s+(\d+:\d+:\d+\.\d+)',c['raw'])
    newraw=c['raw'].replace(old.group(0),fmt(c['new_s'])+' --> '+fmt(c['new_e']),1)
    txt=txt.replace(c['raw'],newraw,1)
open(outvtt,'w',encoding='utf-8').write(txt)
print('\n'.join(report))
for f in ('.mix.wav','.orig.wav','.full.wav','.final.wav'): os.remove(tmp+f)
json.dump([dict(s=c['new_s'],e=c['new_e'],text=c['text']) for c in cues],open(tmp+'.cues.json','w'))
