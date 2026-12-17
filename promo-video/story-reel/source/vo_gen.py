import sys, json, io, wave, warnings
import numpy as np, soundfile as sf
warnings.filterwarnings('ignore')
from piper import PiperVoice, SynthesisConfig
D='vits-piper-ne_NP-chitwan-medium'  # Piper model from the sherpa-onnx tts-models release
voice=PiperVoice.load(f'{D}/ne_NP-chitwan-medium.onnx'); SR=voice.config.sample_rate
LINES=[
 'नेपालगन्जको एउटा सानो कोठा। एउटा विद्यार्थी, र एउटा ठूलो आइडिया।',
 'तर प्रश्न एउटै थियो। यो आइडिया कहाँ बनाउने? कसलाई देखाउने?',
 'अब, जवाफ आइसकेको छ!',
 'ह्याकफेस्ट दुई हजार छब्बीस। प्रोभिन्सियल ह्याकाथन बाँके। नेपालगन्जमै, पहिलो पटक!',
 'छत्तीस घण्टा, नन स्टप। साथीहरूसँग टिम बनाउनुहोस्, र सुरु गर्नुहोस्।',
 'एआई, वेब थ्री, साइबर सेक्युरिटी, फिनटेक, एडटेक, हेल्थटेक। छनोट तपाईंको।',
 'आइडियाबाट प्रोटोटाइप। प्रोटोटाइपबाट लाइभ डेमो!',
 'डिसेम्बर चौबीस देखि छब्बीस, लुम्बिनी प्राविधिक विश्वविद्यालय, नेपालगन्ज।',
 'स्कुलका विद्यार्थी हुनुहुन्छ? स्कुल प्रोजेक्ट शोकेस पनि खुला छ!',
 'रजिस्ट्रेसन खुला छ। अब, तपाईंको पालो!',
 'निस्क, ह्याकफेस्टको कम्युनिटी पार्टनर। आउनुहोस्, सँगै बनाऔं!',
]
def trim(a,thr=0.01):
    i=np.where(np.abs(a)>thr)[0]; return a[max(0,i[0]-200):i[-1]+600]
out=[]
for k,t in enumerate(LINES):
    buf=io.BytesIO()
    with wave.open(buf,'wb') as w:
        voice.synthesize_wav(t,w,syn_config=SynthesisConfig(length_scale=1/1.08,noise_scale=0.667,noise_w_scale=0.8))
    buf.seek(0); a,_=sf.read(buf,dtype='float32'); a=trim(a)
    sf.write(f'vo/l{k:02d}.wav',a,SR); out.append(round(len(a)/SR,2))
print(SR, out, sum(out))
