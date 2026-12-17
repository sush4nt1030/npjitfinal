import io, wave, warnings, sys
import numpy as np, soundfile as sf
warnings.filterwarnings('ignore')
from piper import PiperVoice, SynthesisConfig
M=sys.argv[1]
D=f'vits-piper-{M}'  # Piper model from the sherpa-onnx tts-models release
voice=PiperVoice.load(f'{D}/{M}.onnx'); SR=voice.config.sample_rate
STARTS=[0.5,5.3,10.3,12.8,18.8,23.8,29.8,33.8,38.8,43.3,47.8,53.6]
LINES=[
 'A small room in Nepalgunj. One student. One big idea.',
 'But one question remained. Where do I build it? Who will see it?',
 'Now, the answer is here!',
 'HackFest twenty twenty-six. The Provincial Hackathon, Banke. For the first time, right here in Nepalgunj!',
 'Thirty-six hours, non-stop. Build your team, and start creating.',
 'A.I., Web three, Cybersecurity, FinTech, EdTech, HealthTech. The choice is yours.',
 'From idea, to prototype. From prototype, to live demo!',
 'December twenty-four to twenty-six. Lumbini Technological University, Nepalgunj.',
 'School students? The School Project Showcase is live too!',
 'Registration is open. Now, it is your turn!',
 'NISC, proud Community Partner of HackFest. Let us build together!',
]
def trim(a,thr=0.01):
    i=np.where(np.abs(a)>thr)[0]; return a[max(0,i[0]-200):i[-1]+600]
rep=[]
for k,t in enumerate(LINES):
    slot=STARTS[k+1]-STARTS[k]-0.25; sp=1.05
    for _ in range(6):
        buf=io.BytesIO()
        with wave.open(buf,'wb') as w:
            voice.synthesize_wav(t,w,syn_config=SynthesisConfig(length_scale=1/sp,noise_scale=0.6,noise_w_scale=0.8))
        buf.seek(0); a,_=sf.read(buf,dtype='float32'); a=trim(a); d=len(a)/SR
        if d<=slot: break
        sp*=d/slot*1.02
    sf.write(f'vo_en/l{k:02d}.wav',a,SR); rep.append((round(d,2),round(slot,2),round(sp,2)))
print(rep)
