import io, wave, warnings, sys
import numpy as np, soundfile as sf
warnings.filterwarnings('ignore')
from piper import PiperVoice, SynthesisConfig
M=sys.argv[1]
D=f'vits-piper-{M}'  # Piper model from the sherpa-onnx tts-models release
voice=PiperVoice.load(f'{D}/{M}.onnx'); SR=voice.config.sample_rate
STARTS=[0.3,5.15,10.15,12.65,18.65,23.65,29.65,33.15,38.65,43.15,47.65,53.7]
LINES=['Late at night, in a small room in Nepalgunj, one student has one big idea.',
 'But there was always one big question: where do I build it, and who will ever see it?',
 'Now, finally, the answer is here!',
 'This is HackFest twenty twenty-six, the Provincial Hackathon in Banke, happening for the first time in Nepalgunj!',
 'For thirty-six hours, non-stop, you build a team with your friends, and start creating.',
 'Pick your track: A.I., Web three, Cybersecurity, FinTech, EdTech or HealthTech. Your choice.',
 'Turn your idea into a prototype, then into a live demo.',
 'December twenty-four to twenty-six, at Lumbini Technological University, Nepalgunj.',
 'And if you are a school student, the School Project Showcase is already live.',
 'Registration is now open, so do not wait. Now, it is your turn!',
 'NISC is proud to be the official Community Partner of HackFest. Let us build it together!']
def trim(a,thr=0.01):
    i=np.where(np.abs(a)>thr)[0]; return a[max(0,i[0]-200):i[-1]+600]
rep=[]
for k,t in enumerate(LINES):
    slot=STARTS[k+1]-STARTS[k]-0.2; sp=1.05
    for _ in range(6):
        buf=io.BytesIO()
        with wave.open(buf,'wb') as w:
            voice.synthesize_wav(t,w,syn_config=SynthesisConfig(length_scale=1/sp,noise_scale=0.6,noise_w_scale=0.8))
        buf.seek(0); a,_=sf.read(buf,dtype='float32'); a=trim(a); d=len(a)/SR
        if d<=slot: break
        sp*=d/slot*1.02
    sf.write(f'vo_en/l{k:02d}.wav',a,SR); rep.append((round(d,2),round(slot,2),round(sp,2)))
print(rep)
