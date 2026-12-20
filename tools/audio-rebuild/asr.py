"""Global ASR check: transcribe the film, align with the caption text, report inserted/repeated words."""
import sys,json,re,difflib,subprocess,soundfile as sf
from faster_whisper import WhisperModel
mp4,cj=sys.argv[1:3]; model=sys.argv[3] if len(sys.argv)>3 else 'small.en'
cues=json.load(open(cj))
subprocess.run(['ffmpeg','-v','error','-y','-i',mp4,'-ac','1','-ar','16000','/tmp/work/asr.wav'])
a,_=sf.read('/tmp/work/asr.wav',dtype='float32')
m=WhisperModel(model,device='cpu',compute_type='int8',cpu_threads=4)
segs,_=m.transcribe(a,word_timestamps=True,beam_size=5,language='en',condition_on_previous_text=False)
words=[w for s in segs for w in s.words]
AL={'plug in':'plugin','plug ins':'plugins','app delivery':'appdelivery','clod':'claude','cloud':'claude','open text':'opentext','claudeskill':'claude skill','core sdps':'core sdp s'}
NUM={'1':'one','2':'two','3':'three','4':'four','5':'five','6':'six','7':'seven','8':'eight','9':'nine','10':'ten'}
def norm(t):
    t=t.lower().replace('-',' ').replace('/',' slash ').replace('.',' ')
    t=re.sub(r"[^a-z0-9' ]",' ',t); t=' '.join(NUM.get(x,x) for x in t.split())
    for k,v in AL.items(): t=re.sub(r'\b'+k+r'\b',v,t)
    return t.split()
ref=[];rt=[]
for c in cues:
    for w in norm(c['text']): ref.append(w); rt.append(c['s'])
hyp=[];ht=[]
for w in words:
    for x in norm(w.word): hyp.append(x); ht.append(w.start)
bad=0
for op,i1,i2,j1,j2 in difflib.SequenceMatcher(None,ref,hyp,autojunk=False).get_opcodes():
    if op in('insert','replace') and (j2-j1)>(i2-i1):
        t=ht[j1]; bad+=1
        print(f"{int(t//60)}:{t%60:05.2f} {op}: script '{' '.join(ref[max(0,i1-4):i2+3])}' | heard '{' '.join(hyp[max(0,j1-4):j2+3])}'")
print('flagged',bad)
