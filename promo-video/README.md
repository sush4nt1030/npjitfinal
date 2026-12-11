# NISC × HackFest 2026 — promo video

**Files:**
- `NISC-HackFest-2026-promo-voiceover.mp4`: **final video with the Nepali voice-over**
- `NISC-HackFest-2026-promo.mp4`: music and sound effects only, no voice
- `NISC-HackFest-2026-voiceover-ne.mp3`: the voice track on its own

Video format: · 1080×1920 (9:16 vertical: Reels, TikTok, Facebook/YouTube Shorts, WhatsApp Status) · 48 s · 30 fps

Original music and sound effects are built in. On-screen Nepali subtitles show the voice-over script, so the video also works with the sound off.

## Nepali voice-over script (with timings)

Record each line so it **starts at the time shown** and finishes before the next one. Speak with energy, like a hype announcer, and keep it natural, not robotic.

| Time | Scene | देवनागरी (read this) | Roman |
|---|---|---|---|
| 0.3–3.8s | Hook — terminal + "नेपालगन्जमा पहिलो पटक!" | नेपालगन्जमा पहिलो पटक… यस्तो ह्याकाथन हुँदैछ! | Nepalgunj ma pahilo patak… yesto hackathon hudai chha! |
| 4.2–7.8s | Logo drop — HackFest 2026 | ह्याकफेस्ट २०२६ — प्रोभिन्सियल ह्याकाथन बाँके! | HackFest 2026 — Provincial Hackathon Banke! |
| 8.2–11.8s | 36 HOURS counter | छत्तीस घण्टा, नन-स्टप — आइडिया, कोड र टिमवर्क। | Chhattis ghanta, non-stop — idea, code ra teamwork. |
| 12.2–15.8s | IDEA → CODE → DEMO | समस्या छान्नुहोस्, समाधान बनाउनुहोस्, लाइभ डेमो देखाउनुहोस्। | Samasya chhannuhos, samadhan banaunuhos, live demo dekhaunuhos. |
| 16.2–21.8s | 6 tracks | एआई, वेब थ्री, साइबर सेक्युरिटी, फिनटेक, एडटेक र हेल्थटेक — तपाईंको ट्र्याक कुन? | AI, Web3, Cyber Security, FinTech, EdTech ra HealthTech — tapaiko track kun? |
| 22.2–25.8s | Who can join | प्लस टु र ब्याचलर्सका विद्यार्थीहरू — टिम बनाउनुहोस्, तयार हुनुहोस्! | Plus two ra Bachelor's ka bidyarthiharu — team banaunuhos, tayar hunuhos! |
| 26.2–31.8s | Date & venue | डिसेम्बर २४ देखि २६, लुम्बिनी प्राविधिक विश्वविद्यालय, नेपालगन्ज। | December 24 dekhi 26, Lumbini Prabidhik Bishwobidyalaya, Nepalgunj. |
| 32.2–35.8s | School Project Showcase | स्कुलका विद्यार्थीहरूका लागि स्कुल प्रोजेक्ट शोकेस पनि लाइभ छ! | School ka bidyarthiharu ka lagi School Project Showcase pani live chha! |
| 36.2–41.8s | Registration open | रजिस्ट्रेसन खुला छ — अहिले नै दर्ता गर्नुहोस्! | Registration khula chha — ahile nai darta garnuhos! |
| 42.2–47.4s | Organiser + NISC (Community Partner) | आयोजक: साइबेरियम टेक्नोलोजिज · कम्युनिटी पार्टनर: निस्क। सँगै बनाऔं! | Aayojak: Cyberium Technologies · Community Partner: NISC. Sangai banaun! |

### Full script as one paragraph (for the voice artist)

नेपालगन्जमा पहिलो पटक… यस्तो ह्याकाथन हुँदैछ! ह्याकफेस्ट २०२६ — प्रोभिन्सियल ह्याकाथन बाँके! छत्तीस घण्टा, नन-स्टप — आइडिया, कोड र टिमवर्क। समस्या छान्नुहोस्, समाधान बनाउनुहोस्, लाइभ डेमो देखाउनुहोस्। एआई, वेब थ्री, साइबर सेक्युरिटी, फिनटेक, एडटेक र हेल्थटेक — तपाईंको ट्र्याक कुन? प्लस टु र ब्याचलर्सका विद्यार्थीहरू — टिम बनाउनुहोस्, तयार हुनुहोस्! डिसेम्बर २४ देखि २६, लुम्बिनी प्राविधिक विश्वविद्यालय, नेपालगन्ज। स्कुलका विद्यार्थीहरूका लागि स्कुल प्रोजेक्ट शोकेस पनि लाइभ छ! रजिस्ट्रेसन खुला छ — अहिले नै दर्ता गर्नुहोस्! आयोजक: साइबेरियम टेक्नोलोजिज · कम्युनिटी पार्टनर: निस्क। सँगै बनाऔं!

## About the voice

The voice-over is generated with an open-source Nepali neural voice: Piper “ne_NP chitwan medium”, CC0 dataset from OHF-Voice. Numbers and English words are written in Devanagari (दुई हजार छब्बीस, एआई, वेब थ्री…) so it pronounces them naturally. It is a synthetic voice, not a recorded person. To swap in a real voice artist later, use the steps below.

## Replacing it with your own recording

1. Record the script above in one take (phone voice memo is fine), following the timings. Export as `voice.wav` or `voice.mp3` into this folder.
2. Run:

```bash
bash add-voice.sh voice.mp3
```

This creates `NISC-HackFest-2026-promo-with-voice.mp4`: your voice on top, with the music automatically ducked under it. Optional: pass a delay in seconds as a second argument (`bash add-voice.sh voice.mp3 0.3`) if your recording starts early.

## Facts used (all from the official HackFest details already on the NISC site)

- HackFest 2026 – Provincial Hackathon Banke, organised by Cyberium Technologies Pvt. Ltd.
- 36-hour team hackathon · 24–26 December 2026 · Lumbini Technological University, Nepalgunj, Banke
- Open to +2 and bachelor’s students · Tracks: AI & ML, Web3 & Blockchain, Cybersecurity, FinTech, EdTech, HealthTech
- School Project Showcase live: hackfest.cyberiumtech.com.np/showcase
- Registration open: hackfest.cyberiumtech.com.np/register
- NISC is the official Community Partner
- “First time in Nepalgunj” is NISC’s own claim (from the brief)
