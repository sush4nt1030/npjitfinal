# NISC × HackFest 2026 — Story Reel

- `../NISC-HackFest-2026-story-reel.mp4`: final reel. 1080×1920, 30 fps, 54 s, with Nepali voice-over, Nepali subtitles burned in, chiptune music and 8-bit SFX.
- `../NISC-HackFest-2026-story-reel-music-only.mp4`: the same reel with music and SFX only. Use it to record your own voice over it with `../add-voice.sh`, and set the input file name in that script.

**Style:** comic / pixel-art. It uses a cream paper dot grid, thick black outlines and hard shadows, with yellow, blue, pink and green accents. Scenes change with comic panel wipes, and the music is original chiptune at 120 BPM.

**Voice:** offline Piper Nepali TTS (`ne_NP-chitwan-medium`). The voice is synthetic. For a real human voice, record the lines below over the music-only version.

## Story and script

| Time | Scene | Nepali voice-over |
|---|---|---|
| 0–5 s | Night in a small room in Nepalgunj, a pixel-art student at a laptop. A lightbulb pops on. "ONE STUDENT. ONE BIG IDEA." | नेपालगन्जको एउटा सानो कोठा। एउटा विद्यार्थी, र एउटा ठूलो आइडिया। |
| 5–10 s | A giant "?" appears. "WHERE DO I BUILD IT? WHO SEES IT?" | तर प्रश्न एउटै थियो — यो आइडिया कहाँ बनाउने? कसलाई देखाउने? |
| 10–12.5 s | Comic sunburst: "THE ANSWER IS HERE." | अब, जवाफ आइसकेको छ! |
| 12.5–18.5 s | The HackFest 2026 logo slams in, then "PROVINCIAL HACKATHON · BANKE", the sticker "FIRST TIME IN NEPALGUNJ!" and "By Cyberium Technologies" | ह्याकफेस्ट २०२६ — प्रोभिन्सियल ह्याकाथन बाँके। नेपालगन्जमै, पहिलो पटक! |
| 18.5–23.5 s | A counter runs 00 → 36 HOURS NON-STOP. A team assembles, then "Open to +2 students · Bachelor's" | ३६ घण्टा, नन-स्टप। साथीहरूसँग टिम बनाउनुहोस्, र सुरु गर्नुहोस्। |
| 23.5–29.5 s | "Pick your track", with six track cards (AI & ML, Web3 & Blockchain, Cybersecurity, FinTech, EdTech, HealthTech) | एआई, वेब३, साइबर सेक्युरिटी, फिनटेक, एडटेक, हेल्थटेक — छनोट तपाईंको। |
| 29.5–33.5 s | A 0H → 36H path: IDEA → CODE → BUILD → DEMO | आइडियाबाट प्रोटोटाइप, प्रोटोटाइपबाट लाइभ डेमो! |
| 33.5–38.5 s | Event ticket: DEC 24–26, 2026 · Lumbini Technological University, Nepalgunj, Banke | डिसेम्बर २४–२६, लुम्बिनी प्राविधिक विश्वविद्यालय, नेपालगन्ज। |
| 38.5–43 s | "School students?" A browser shows the School Project Showcase marked LIVE NOW, at hackfest.cyberiumtech.com.np/showcase | स्कुलका विद्यार्थी हुनुहुन्छ? स्कुल प्रोजेक्ट शोकेस पनि खुला छ! |
| 43–47.5 s | Game screen "PRESS START". The REGISTER button is clicked, a "REGISTRATION OPEN" stamp lands, then the URL hackfest.cyberiumtech.com.np/register and "YOUR TURN." | रजिस्ट्रेसन खुला छ। अब, तपाईंको पालो! |
| 47.5–54 s | End card: HackFest 2026, "Organised by Cyberium Technologies Pvt. Ltd.", × NISC, "Official Community Partner", "Let's build together." | निस्क, ह्याकफेस्टको कम्युनिटी पार्टनर। आउनुहोस्, सँगै बनाऔं! |

## Rebuild

From `source/`, run these steps in order:

1. Run `python3 vo_gen.py` to make the voice lines (needs `pip install piper-tts` and the Piper model).
2. Run `python3 audio.py` to make `music.wav` and `voice.wav`.
3. Run `mkdir frames && node render.js` to render the frames with Playwright.
4. Encode with ffmpeg, using the same mix as `../add-voice.sh`.
