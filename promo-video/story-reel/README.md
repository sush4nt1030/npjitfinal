# NISC × HackFest 2026 — Story Reel

- `../NISC-HackFest-2026-story-reel.mp4`: final reel. 1080×1920, 30 fps, 54 s, with a continuous English voice-over (no subtitles), chiptune music and 8-bit SFX.
- `../NISC-HackFest-2026-story-reel-music-only.mp4`: the same reel with music and SFX only. Use it to record your own voice over it with `../add-voice.sh`, and set the input file name in that script.

**Style:** comic / pixel-art. It uses a cream paper dot grid, thick black outlines and hard shadows, with yellow, blue, pink and green accents. Scenes change with comic panel wipes, and the music is original chiptune at 120 BPM.

**Voice:** offline Piper English TTS (`en_US-ryan-high`). The voice is synthetic. For a real human voice, record the lines below over the music-only version.

## Story and script

| Time | Scene | Voice-over |
|---|---|---|
| 0–5 s | Night in a small room in Nepalgunj, a pixel-art student at a laptop. A lightbulb pops on. "ONE STUDENT. ONE BIG IDEA." | Late at night, in a small room in Nepalgunj, one student has one big idea. |
| 5–10 s | A giant "?" appears. "WHERE DO I BUILD IT? WHO SEES IT?" | But there was always one big question: where do I build it, and who will ever see it? |
| 10–12.5 s | Comic sunburst: "THE ANSWER IS HERE." | Now, finally, the answer is here! |
| 12.5–18.5 s | The HackFest 2026 logo slams in, then "PROVINCIAL HACKATHON · BANKE", the sticker "FIRST TIME IN NEPALGUNJ!" and "By Cyberium Technologies" | This is HackFest 2026, the Provincial Hackathon in Banke, happening for the first time in Nepalgunj! |
| 18.5–23.5 s | A counter runs 00 → 36 HOURS NON-STOP. A team assembles, then "Open to +2 students · Bachelor's" | For 36 hours, non-stop, you build a team with your friends, and start creating. |
| 23.5–29.5 s | "Pick your track", with six track cards (AI & ML, Web3 & Blockchain, Cybersecurity, FinTech, EdTech, HealthTech) | Pick your track: AI, Web3, Cybersecurity, FinTech, EdTech or HealthTech. Your choice. |
| 29.5–33.5 s | A 0H → 36H path: IDEA → CODE → BUILD → DEMO | Turn your idea into a prototype, then into a live demo. |
| 33.5–38.5 s | Event ticket: DEC 24–26, 2026 · Lumbini Technological University, Nepalgunj, Banke | December 24–26, at Lumbini Technological University, Nepalgunj. |
| 38.5–43 s | "School students?" A browser shows the School Project Showcase marked LIVE NOW, at hackfest.cyberiumtech.com.np/showcase | And if you are a school student, the School Project Showcase is already live. |
| 43–47.5 s | Game screen "PRESS START". The REGISTER button is clicked, a "REGISTRATION OPEN" stamp lands, then the URL hackfest.cyberiumtech.com.np/register and "YOUR TURN." | Registration is now open, so don't wait. Now, it's your turn! |
| 47.5–54 s | End card: HackFest 2026, "Organised by Cyberium Technologies Pvt. Ltd.", × NISC, "Official Community Partner", "Let's build together." | NISC is proud to be the official Community Partner of HackFest. Let's build it together! |

## Rebuild

From `source/`, run these steps in order:

1. Run `python3 vo_en.py en_US-ryan-high` to make the voice lines (needs `pip install piper-tts` and the Piper model).
2. Run `python3 audio.py` to make `music.wav` and `voice.wav`.
3. Run `mkdir frames && node render.js` to render the frames with Playwright.
4. Encode with ffmpeg, using the same mix as `../add-voice.sh`.
