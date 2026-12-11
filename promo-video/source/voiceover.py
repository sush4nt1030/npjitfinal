"""Synthesize the Nepali voice-over, fitting each line into its time slot."""
import sys, json
import numpy as np, soundfile as sf, io, wave, warnings
warnings.filterwarnings('ignore')
from piper import PiperVoice, SynthesisConfig

model = sys.argv[1]          # chitwan | google
sid = int(sys.argv[2]) if len(sys.argv) > 2 else 0
out = sys.argv[3] if len(sys.argv) > 3 else f'vo_{model}.wav'
d = f'vits-piper-ne_NP-{model}-medium'
voice = PiperVoice.load(f'{d}/ne_NP-{model}-medium.onnx')
def gen(text, speed):
    buf = io.BytesIO()
    with wave.open(buf, 'wb') as w:
        voice.synthesize_wav(text, w, syn_config=SynthesisConfig(speaker_id=sid if model=='google' else None, length_scale=1/speed, noise_scale=0.667, noise_w_scale=0.8))
    buf.seek(0); a, sr = sf.read(buf, dtype='float32'); return a
SR = voice.config.sample_rate

# (start, end, spoken text written fully in Devanagari so the phonemizer reads it naturally)
LINES = [
 (0.3, 3.8, 'नेपालगन्जमा पहिलो पटक, यस्तो ह्याकाथन हुँदैछ!'),
 (4.2, 7.8, 'ह्याकफेस्ट दुई हजार छब्बीस! प्रोभिन्सियल ह्याकाथन बाँके!'),
 (8.2, 11.8, 'छत्तीस घण्टा, नन स्टप! आइडिया, कोड र टिमवर्क।'),
 (12.2, 15.8, 'समस्या छान्नुहोस्, समाधान बनाउनुहोस्, लाइभ डेमो देखाउनुहोस्।'),
 (16.2, 21.8, 'एआई, वेब थ्री, साइबर सेक्युरिटी, फिनटेक, एडटेक र हेल्थटेक। तपाईंको ट्र्याक कुन?'),
 (22.05, 25.9, 'प्लस टु र ब्याचलर्सका विद्यार्थीहरू, टिम बनाउनुहोस्, तयार हुनुहोस्!'),
 (26.2, 31.8, 'डिसेम्बर चौबीस देखि छब्बीस, लुम्बिनी प्राविधिक विश्वविद्यालय, नेपालगन्ज।'),
 (32.2, 35.8, 'स्कुलका विद्यार्थीहरूका लागि, स्कुल प्रोजेक्ट शोकेस पनि लाइभ छ!'),
 (36.2, 41.8, 'रजिस्ट्रेसन खुला छ! अहिले नै दर्ता गर्नुहोस्!'),
 (42.2, 47.9, 'आयोजक, साइबेरियम टेक्नोलोजिज। कम्युनिटी पार्टनर, निस्क। आउनुहोस्, सँगै बनाऔं!'),
]
TOTAL = 48.0
track = np.zeros(int(TOTAL * SR), dtype=np.float32)
report = []
def trim(a, thr=0.01):
    idx = np.where(np.abs(a) > thr)[0]
    return a[max(0, idx[0] - 200): idx[-1] + 400] if len(idx) else a
for s, e, text in LINES:
    slot = e - s - 0.15
    speed = 1.08                     # slightly brisk, promo energy
    for _ in range(6):
        a = trim(gen(text, speed))
        dur = len(a) / SR
        if dur <= slot: break
        speed *= dur / slot * 1.02
    i = int(s * SR); track[i:i + len(a)] += a[:len(track) - i]
    report.append((s, round(dur, 2), round(slot, 2), round(speed, 2)))
sf.write(out, track, SR)
print(json.dumps(report))
