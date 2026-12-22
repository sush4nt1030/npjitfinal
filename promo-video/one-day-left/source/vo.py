import io, wave, warnings, json
import numpy as np, soundfile as sf
warnings.filterwarnings('ignore')
from piper import PiperVoice, SynthesisConfig
M='en_US-ryan-high'; D=f'vits-piper-{M}'  # Piper model from the sherpa-onnx tts-models release
voice=PiperVoice.load(f'{D}/{M}.onnx'); SR=voice.config.sample_rate
CUTS=[0,4,8,12,18,22,26,30,36,40]
LINES=[
 'One day left. The countdown is on.',
 'HackFest twenty twenty-six. The Provincial Hackathon of Banke.',
 'Thirty-six hours. Non-stop. Right here in Nepalgunj.',
 'Six tracks. A.I., Web three, Cybersecurity, FinTech, EdTech, HealthTech.',
 'For plus two and bachelor students. Bring your team.',
 'School students? The School Project Showcase is waiting for you.',
 'Organised by Cyberium Technologies, with NISC as Community Partner.',
 'December twenty-four to twenty-six. Register now at hackfest dot cyberiumtech dot com dot n p.',
 'This is your moment. Build it.',
]
def trim(a,thr=0.01):
    i=np.where(np.abs(a)>thr)[0]; return a[max(0,i[0]-200):i[-1]+600]
rep=[]
for k,t in enumerate(LINES):
    slot=CUTS[k+1]-CUTS[k]-0.35; sp=1.05
    for _ in range(6):
        buf=io.BytesIO()
        with wave.open(buf,'wb') as w:
            voice.synthesize_wav(t,w,syn_config=SynthesisConfig(length_scale=1/sp,noise_scale=0.6,noise_w_scale=0.8))
        buf.seek(0); a,_=sf.read(buf,dtype='float32'); a=trim(a); d=len(a)/SR
        if d<=slot: break
        sp*=d/slot*1.02
    sf.write(f'vo/l{k:02d}.wav',a,SR); rep.append((k,round(d,2),round(slot,2),round(sp,2)))
print(rep)
