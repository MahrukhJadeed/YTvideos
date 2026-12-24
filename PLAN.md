# CyRukh — channel plan and video guide

Channel: **CyRukh** ("your direction in cyber"), run by Mahrukh (MI), a cybersecurity
professional with an SQA and penetration-testing background. Audience: everyday phone users,
especially in Saudi Arabia, Pakistan and the Gulf. Tone: friendly, clear, no jargon, no
fear-mongering. Every video must teach something accurate and useful.

## Series: "Cyber Safe in 40 Seconds" (chapters)
Recurring character **Sara** (cute flat cartoon: long brown hair, green hair clip, purple top), the learner,
and from Chapter 3 her mentor **CyRukh** (friendly shield-bot from the channel logo). **From Chapter 4 CyRukh is a girl** (MI, Dec 9: CyRukh is MI herself): same shield + compass, with lashes, sparkly eyes and blush, no bow; voice af_bella. Put `girl` in `mentor.txt` in the build folder (or `mentor(..., look="girl")`).
Each chapter Sara faces a new threat and her **security score** goes up (Ch2 ended at 6/10).
Every video ends with a teaser for the next chapter and "Follow CyRukh" (voice says "Cy Rookh").

| # | Topic | Key teaching points | Sara score after |
|---|---|---|---|
| 1 | What is cybersecurity (posted/queued) | private/correct/available; attacks trick you | 2/10 |
| 2 | Lock your phone (posted) | 6-digit PIN + biometrics, no 1234/birthday, auto-lock, hide notifications, Find My | 6/10 |
| 3 | The password mistake almost everyone makes (theme ocean, contrarian hook, sent to MI) | reusing passwords → one leak opens everything; long passphrases (3–4 random words); unique per account; password manager; check haveibeenpwned.com | 7/10 |
| 4 | Two-factor authentication: your second lock (theme sunset, list hook, female CyRukh, sent to MI) | what 2FA is; authenticator app > SMS; never share OTP with anyone, even "bank staff" | 8/10 |
| 5 | Spot a fake message (phishing) (theme neon, story hook, sent to MI) | urgency, threats, prizes; check sender; don't tap links — open the official app; report & delete | 9/10 |
| 6 | Public Wi-Fi (theme midnight, question hook, sent to MI) | fake hotspots; avoid banking on public Wi-Fi; use mobile data; auto-join off + forget network; check HTTPS | 9.5/10 |
| 7 | App permissions (theme circuit, contrarian hook, sent to MI) | review camera/mic/location; location only while using; delete unused apps; official stores only | 9.6/10 |
| 8 | Why updates matter (theme aurora, list hook, sent to MI) | updates patch security holes; turn on auto-update for OS and apps | 9.7/10 |
| 9 | Secure your banking app | official app only, app lock, transaction alerts, never screen-share, log out on shared devices | 9.8/10 |
| 10 | What the padlock (HTTPS) really means (theme cipher, negative-command hook, built Dec 15) | encrypts the connection; does NOT mean the site is honest | 9.9/10 |
| 11 | SIM-swap attacks | what it is; add a SIM PIN / carrier account PIN; signs your SIM was taken | 10/10 (FINAL chapter: MI, Dec 16) |
| ~~12~~ | DROPPED (MI, Dec 16: the series ends with Ch11) — What a penetration tester does | ethical hacking, Burp Suite shown safely, how companies get tested (Mahrukh's own field) | — |

After Ch12: Season 2 "Scam Alert" (see "Season plan + growth engine" below). Fintech Decoded later.

## Video style rules (from Chapter 3 on) — MI's requests, Dec 2026
- **Two characters (from Ch3).** Sara is the learner: she makes the everyday mistake or asks the
  question. **CyRukh** (the mentor: the shield-bot from the logo, `mentor()` in engine.py, female from Ch4 (voice
  af_bella; Ch3 used am_michael), spoken as "Cy Rookh") explains the fix. Write lines.json as a dialogue with speaker
  prefixes ("Sara: ..." / "CyRukh: ..."); tts_gen.py gives each a separate voice + voice_<name>.wav.
  Lip-sync: `sara(..., talk=talk("sara"))`, `mentor(..., talk=talk("cyrukh"))` — only the speaker's
  mouth moves. Show each line in a `speech()` bubble above whoever speaks. CyRukh says the
  teaser and "Follow Cy Rookh" at the end; Sara announces her new score.
- **Layout & text size (MI: "move up, text bigger").** Characters stand higher: Sara neck at about
  y≈1060, CyRukh centre about y≈990, name labels at y≈1440 (size 46). Keep everything important
  above y≈1500: YouTube's title and buttons cover the bottom of a Short. Speech bubbles size 54
  (engine default), chapter tag size 40, body captions at least 50. Never go smaller.
- **Sara talks.** The voice is Sara's voice. Whenever Sara is on screen she must speak with a
  lip-synced mouth: `sara(..., talk=talk())`. In scenes where Sara is not the main visual, show the
  small talking presenter card: `presenter(fr, tg, x, y, s)` (call it from render_frame after the
  scene function, as in the Chapter 2 demo: `PRESENT = {scene_index: (x, y, s)}`). Call
  `set_now(tg)` at the top of render_frame. Sara should be visible talking in most scenes.
- **New background every chapter.** Write a theme name to `theme.txt` in the build folder:
  matrix, neon, ocean, sunset, midnight, circuit. Never reuse the previous chapter's theme
  (Ch1–2 used matrix). Use the same theme in the thumbnail.
- **Hook first.** The first spoken line and its on-screen text appear at t≈0 — no slow intro.
- **On-screen captions** for every key line (many people watch muted).
- **Curiosity loop + replay ending.** Promise something early ("the last tip is the one most
  people skip") and pay it off; end on a line that loops back to the opening.
- **Rotate hook types** across chapters: question → contrarian → list → story.
- Check stills where the presenter card is shown to make sure it covers nothing.

## How to make a new chapter (for the daily agent)
Work in a copy of `pipeline/` (all scripts read/write the current folder; set `VID_DIR` to it).
1. Setup: `pip install --break-system-packages kokoro-onnx soundfile`; download voice model into
   `$TTS_DIR` (e.g. ~/tts):
   - https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx
   - https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin
   Fonts used: Poppins (/usr/share/fonts/truetype/google-fonts) and DejaVu Sans Mono.
2. Write `lines.json` (list of scenes, each a list of spoken lines). Aim 35–45 s total (MI, Dec 13; was 55–70 s); hook in
   first line; write "E-M-I" for EMI, "Cy Rookh" for CyRukh, spell numbers in words.
   Run `TTS_SPEED=1.12 python3 tts_gen.py` → voice.wav + timing.json (prints durations).
3. Copy `example_chapter2.py` to `chN.py` and rewrite the scene functions (one per scene; use
   `CUES[i]` / `LINES[i]` so visuals pop in exactly when the voice says them). Reuse helpers:
   `sara()`, `hacker()`, `phone()`, `lock()`, `shield()`, `icon()`, `glitch()`, `glow()`, `pop()`.
4. Check frames before the full render: `python3 chN.py still <scene> <t>`; look at them; fix overlaps.
5. Thumbnail: adapt `example_thumbnail.py` (CHAPTER badge, short question hook in big text, Sara,
   CyRukh logo) → `Chapter N thumbnail.jpg`.
6. Render: `python3 audio.py` (edit its per-scene sound effects if needed), render all scenes in
   parallel (`python3 chN.py scene i`), concat (NO thumbnail intro), mix
   (music 0.5, voice 1.6, sfx 0.85, alimiter) — see commands in this guide's
   history or the Chapter 2 build.
7. Commit `cyber-chapter-N.mp4` + `cyber-chapter-N-thumbnail.jpg` and add a queue item
   (status "ready") with title, description (bullet summary + hashtags), tags, pinned comment.

### Render commands used for Chapter 2 (run inside the build folder)
```
python3 audio.py
for i in $(seq 0 $((NSCENES-1))); do python3 chN.py scene $i & done; wait
# NO intro.mp4 any more (Dec 13): the video starts directly with scene 0; set INTRO = 0.0 in audio.py
rm -f list.txt; for i in $(seq 0 $((NSCENES-1))); do echo "file 'scene$i.mp4'" >> list.txt; done
ffmpeg -y -f concat -safe 0 -i list.txt -c copy video.mp4
ffmpeg -y -i music.wav -i voice.wav -i sfx.wav -filter_complex "[0]volume=0.5[m];[1]aresample=44100,volume=1.6[v];[2]volume=0.85[s];[m][v][s]amix=inputs=3:duration=first:normalize=0,alimiter=limit=0.95[a]" -map "[a]" -c:a aac -b:a 160k mix.m4a
ffmpeg -y -i video.mp4 -i mix.m4a -map 0:v -map 1:a -c copy -shortest -movflags +faststart final.mp4
```
Keep files under 90 MB (Windsor limit 100 MB).

## Growth rules (MI, Dec 13 — after the first week: Ch2 got 1,270 views, most others 10–120)
Why views were low: Shorts get a small test audience first and only spread if people watch to the end; about half
swiped away in the first 1–2 s (a still 0.4 s thumbnail intro made that worse); long JMeter lessons hold only ~17%.
- **Shorts are 35–45 s** (cyber chapters AND JMeter teaser Shorts). Fewer lines, one idea per scene.
- **No still intro frame.** Do NOT prepend the thumbnail (`intro.mp4`); the first frame already shows the hook visual
  and big text, and the voice starts at ~0.25 s (mix without `adelay`, audio.py `INTRO = 0.0`).
- **Big cover title in the first 1.8 s (MI, Dec 13: "I cannot read it, it should be very big").** Instagram and the
  Shorts feed use the opening frame as the cover, and the Instagram grid shows only the middle 3:4 (y≈240–1680) at a
  tiny size. So scene 0 opens (from frame 1, no fade-in) with 2–3 HUGE words: 150 px Poppins Bold, white + gold, thick
  black outline, at y≈380/550, plus a red pill (66 px) at y≈700; speech bubbles start after it (see `cover()` and `TT`
  in pipeline/scam-alert-1). In Buffer set assets video metadata thumbnailOffset 300 (ms) so the cover is that frame.
- **Captions max 2 lines** (≈50 characters in a speech bubble) so they never cover the content area (y 230–550).
- **Topics like Ch2**: personal, specific, everyday scams common in the Gulf/Pakistan (fake delivery SMS, WhatsApp
  code scam, fake "bank employee" call, OTP requests). Template: `pipeline/scam-alert-1/` (WhatsApp code scam, EN + Urdu).
- **Urdu trial (Dec 13):** `scam-alert-1-whatsapp-code-urdu.mp4` = Hindi TTS voices (hf_beta Sara, hf_alpha CyRukh,
  lang "hi", Devanagari text in simple Hindustani words) + Roman Urdu captions (`lang.txt` = ur). Wait for MI's verdict
  before making Urdu versions routinely.
- **JMeter long-lesson thumbnails: new bright style** — `jmeter/thumbs_v2.py <n>` (yellow block, 2–3 HUGE words with
  black outline, one simple visual, big CyRukh + Rayan faces). Add a layout per new lesson.
- **Custom thumbnails need a verified channel** (youtube.com/verify). Try Windsor `update_video_thumbnail` after each
  upload; if YouTube refuses, remind MI to verify.
- **Playlist "JMeter from Zero":** Windsor cannot create playlists. Once MI creates it in Studio (and it shows in the
  `playlist_id` read field), add every JMeter video to it with `add_video_to_playlist`.
- **LinkedIn:** if a LinkedIn channel is connected in Buffer, post JMeter Shorts there too (QA engineers live there).
- The two old travel vlogs were set to private (MI, Dec 13): the channel stays on cyber + fintech + testing.

## Season plan + growth engine (MI, Dec 14)
**Sara series ENDS at Chapter 10 (MI, Dec 16). No Ch11/Ch12 in the old cartoon style. SIM swap becomes Episode 1 of the NEW everyday-scam story series (dark graphic-novel style, one recurring male character MI names, ChatGPT-made scene images, see art/story/). Add the Ep1 link to Ch10's description + pinned comment once it is out.** (Ch9 banking app Dec 14, Ch10 HTTPS padlock Dec 15, Ch11 SIM-swap Dec 16,
Ch12 what a penetration tester does Dec 17; Sara reaches 10/10). **Season 2 = "Scam Alert" (from Dec 18)**, one 35–45 s
Short a day, Sara + CyRukh, same format as `pipeline/scam-alert-1` (big cover title, real-life scam message, the sign,
what to do). Episode #1 = WhatsApp code (made Dec 13). Order (skip any already made):
2 fake "bank employee" call asking for the OTP · 3 "unpaid traffic fine" SMS · 4 job offer that asks you to pay a fee ·
5 "guaranteed profit" investment groups on WhatsApp/Telegram · 6 fake Instagram shop (bank transfer only) ·
7 AI voice-clone call from a "family member" (agree a family code word) · 8 "Hi Mum, this is my new number" ·
9 QR-code stickers over real codes (parking, restaurants) · 10 fake customer-support numbers in search results/replies ·
11 fake Eid / national-day giveaways · 12 "you won a prize, pay the delivery fee" · 13 fake "bank update" app or APK file ·
14 fake "your Instagram will be deleted / copyright violation" DMs · 15 fake Hajj/Umrah package offers ·
16 "pay with gift cards" requests · 17 remote-access app (AnyDesk/TeamViewer) "tech support" scam ·
18 fake rental listings asking for a deposit first · 19 OTP-forwarding "you sent money by mistake, send it back" ·
20 recap: the 5 signs every scam shares. Title format: "<hook question>? 🚨 Scam Alert #N: <topic> #shorts".
No named real companies accused of anything; generic message examples only; no made-up statistics.

**Follow + comment CTA (every Short and carousel):**
- Video: the last line is CyRukh saying "Follow Cy Rookh, and comment SAFE for my free checklist." End card shows
  "FOLLOW + COMMENT SAFE → FREE CHECKLIST" (JMeter videos: "COMMENT JMETER → FREE CHEAT SHEET").
- Instagram/TikTok/LinkedIn caption ends with: "🎁 FREE: my 14-step Phone Safety Checklist (PDF)\n1. Follow @m.cyrukh\n
  2. Comment SAFE\nand I'll send it to your DM!" (JMeter: "Comment JMETER for my free JMeter Cheat Sheet").
- YouTube can't DM: description + pinned comment give the direct link instead:
  Checklist https://raw.githubusercontent.com/MahrukhJadeed/YTvideos/main/freebies/CyRukh-Phone-Safety-Checklist.pdf
  Cheat sheet https://raw.githubusercontent.com/MahrukhJadeed/YTvideos/main/freebies/CyRukh-JMeter-Cheat-Sheet.pdf
- Third keyword (MI, Dec 14): **HACK** → "10 Claude Prompts for Ethical Hackers" PDF
  https://raw.githubusercontent.com/MahrukhJadeed/YTvideos/main/freebies/CyRukh-10-Claude-Prompts-for-Ethical-Hackers.pdf
  for AI / ethical-hacking posts. (MI suggested "crackers"; agreed instead on ETHICAL hackers: cracking/piracy content
  is illegal and gets accounts removed. Everything is defensive and only for systems you own or may test.)
  Later the same idea for testers/testing tools (e.g. "10 Claude prompts for testers", keyword TEST).
- DMs are sent by MI (or ManyChat once she connects it) — the job never DMs anyone.

**Instagram carousel every day** (`carousel/make_carousel.py spec.json carousel/out`): 1080x1350, cover with HUGE words,
one scam / tip / JMeter idea per slide (message example → THE SIGN → WHAT TO DO), last slide = follow + comment SAFE.
Posted by Buffer as an Instagram "post" with all slides as image assets at 19:30 Riyadh. Topics rotate: scam lists,
"settings to change today", ethical-hacker/AI prompts (HACK), JMeter/Playwright "in 7 slides", QA career tips.
**Alternate the two styles** (`"style": "dark"` / `"light"` in the spec) and compare views/saves after a week.
c01 = 7 phone scams (dark, Dec 14), c02 = 10 Claude prompts for ethical hackers (light, comment HACK, Dec 15).

**"Ethical hacker + AI" Short every Friday** (replaces that day's cyber/scam build; MI, Dec 14 — testing-tool topics
come later): one prompt from the HACK PDF in action on a safe, made-up example (report writing, threat model, code
review of sample code, explaining a CVE), showing honestly what the AI got right and what a pentester checks/fixes;
ends with "comment HACK for all 10 prompts". Defensive only, never attack steps.
Same 35–45 s format; sent to MI + Instagram/LinkedIn via Buffer. Only real outputs, no invented results.

**MI's face/voice intro (optional):** if MI adds a vertical clip `mi/intro-<topic>.mp4` (2–3 s, phone held upright,
face in the middle, she says the hook, e.g. "I'm Mahrukh, a penetration tester — here's a scam I see every week"),
use it as the first 2–3 s of the matching Short with the big cover title on top, then cut to the cartoon.

## Reference reels to learn from (MI, Dec 14: "keep these in memory and use them for our reels")
Studied from MI's screenshots. Copy the LESSONS, never their content, characters, designs or claims.
- **adilet.fndr** (faceless "AI tools" reels, 52 posts, ~72K followers; most reels 15K–50K views, best 290K and 1.4M):
  1. **One recurring cartoon avatar in EVERY reel** (himself as a cartoon), small in the bottom-right corner, pointing at
     or reacting to the content. The content fills the top ~70%. → For CyRukh: MI's avatar (the CyRukh hijabi girl)
     as the corner presenter; the scam message / app screen gets most of the frame.
  2. **Editorial typography**: off-white paper or warm textured backgrounds; big black sans-serif text with ONE key word
     in a coloured *italic serif*; a tiny mono label on top like "// 03 · scam alert". Text appears in sync with the voice.
  3. **Real-looking screens**: router admin page, chat app, a social post, a phone notification — big, clean, believable
     (generic, no real logos or real people). His Wi-Fi/router security reel got 18.5K → cyber topics work in this format.
  4. **Topics people already search for**: brand-new releases/news, "free" / "no limit" / "unlimited" benefits, one-line
     hacks. → For CyRukh: new scam waves, new phone safety features, free security tools, AI for ethical hackers.
  5. **Pins his 3 best reels** at the top of the profile; numbered series labels ("// 09 · type one line").
  6. Sells his own tool via a landing page with big claims ("61k followers in 2 months", "$6.5k brand deals") — claims
     we can't verify; don't copy that style of claim.
- **_post2all** (26 posts, ~2K followers in 3 weeks): almost all reels get a few hundred views; ONE reel went viral with
  "Comment SKILLS and I'll DM you all 5 install links" (8.8K comments, 9.2K shares). Light clean design, short bold
  headline, very readable. → our comment-keyword PDFs (SAFE / HACK / JMETER) and the light carousel style.
- **erika.prompts / iknowig / AIwithchan**: comment-keyword giveaways + saveable lists; real faces; big promises.
**How to apply:** new carousels can use the editorial look now (paper background, italic accent word, mono label).
For Shorts, the content-first layout with a small corner presenter is a bigger template change: prototype it first,
show MI, and only switch the daily Shorts after she approves.

## YouTube Shorts via Buffer (MI, Dec 14)
MI connected the CyRukh YouTube channel in Buffer (channel id 6b1feb65ce80d47a49afa259). **Buffer allows 2 YouTube posts
per day**, so every day the job schedules the 2 oldest cyber Shorts that are not on YouTube yet at **15:00 and 18:00
Riyadh** (catch-up order: Ch8, Ch9, Ch10, ...; Ch1–4 were uploaded by MI, Ch5–6 Dec 14, Ch7 + Scam Alert #1 Dec 15 — MI asked for the WhatsApp Short early because its big cover did best).
Plus the 1 Windsor upload (JMeter) = 3 YouTube videos a day. MI no longer uploads cyber Shorts by hand.
- Use `youtube_file` when the item has one (Ch5–8 `cyber-chapter-N-cover.mp4`: big cover title added, 0.4 s still intro
  removed, made with `pipeline/covers/make_cover.py` + ffmpeg overlay); thumbnailOffset 300.
- Shorts made before Ch10 got a 4 s "COMMENT SAFE" end card with CyRukh's voice appended (`*-yt.mp4`, end card in
  `pipeline/covers/cta-safe-endcard.mp4`); always post the `youtube_file`.
- YouTube descriptions must not contain "<" or ">" (Buffer refuses them): write "Settings → Account", not ">".
- metadata.youtube: type "short", title, categoryId "27", madeForKids false, privacy "public". Description keeps the
  checklist link (clickable on YouTube).

## Hooks + weekly viral research (MI, Dec 14)
- **Hook workflow for every new Short and carousel:** write 5 candidates from different formulas in
  `tools/hooks/hooks.json` (spoken line + on-screen line, 6 words or fewer; the on-screen line becomes the big cover
  title), score them with `python3 tools/hooks/hookscore.py <file>`, use the strongest that is true and concrete.
  Rules from the formula file: no setup (start at the sentence you'd reach at second six), say the number, the first
  frame is a hook too, deliver the promise before the halfway mark. Never invent figures to fit a formula.
  Save the candidates + scores in the build folder (`hooks.txt`) so MI can see why a hook was chosen.
- **Weekly viral research (every Monday, in the daily job):** use WebSearch to find (1) scam waves and cyber-safety
  news people are talking about this week (Saudi Arabia, Gulf, Pakistan, worldwide), (2) phone-safety / AI / testing
  topics that are trending in Shorts and Reels, (3) which hook styles popular creators in the niche use right now.
  Write `research/YYYY-MM-DD.md`: 7 CyRukh topic ideas, each with a draft hook, why it's timely, and source links.
  Use the best ideas to reorder the upcoming Scam Alert / carousel topics. Only report what sources actually say;
  no copying other creators' scripts or visuals. (Reading Instagram itself needs Claude in Chrome on MI's computer —
  if MI pastes findings into the chat, add them to that week's research file.)

## Series 3: "Cyber Case Files" — real attacks, real lessons (MI, Dec 14: Option A approved)
Twice a week (Tuesday + Saturday, from Tue Dec 22) instead of that day's Scam Alert, plus one 4–6 min long version a
month (watch hours). Story beats: huge year + headline (0–2 s) → what happened (timeline, spreading map) → MISTAKE
stamp → how it could have been stopped then → what it means for YOUR phone today → follow + comment SAFE.
Cases (well documented, named by the malware/attack; victims described generally, never blamed by name; sources in the
description; numbers only from sources; no attack instructions): 1988 Morris Worm · 1999 Melissa · 2000 ILOVEYOU ·
2003 SQL Slammer · 2010 Stuxnet · 2014 Heartbleed · 2016 Mirai · 2017 WannaCry · 2017 NotPetya · modern phishing/SIM-swap.
**Look (MI): near-realistic, NOT cartoonish** — documentary / true-crime style: aerial "drone" establishing shots,
slow drifting / sliding camera, push-ins, moody colour grade, film grain, 3D globe/map with spreading lights,
recreated period screens (CRT terminals, old email inbox), sliding newspaper-style headlines (generic, no real
newspaper logos), bass-hit sound design, cuts every 1–2 s, captions. Realistic footage sources: free stock
(Pexels/Pixabay — blocked in this workspace unless MI allows the domains) or AI video (e.g. Higgsfield) generated by
MI from prompts we write. **Any AI or recreated scene is labelled on screen "Dramatization" / "AI recreation"** and
marked as AI/altered content on YouTube and Instagram; never present it as real archival footage.
Status: pilot episode to be shown to MI first; the daily job does NOT build Case Files until MI approves the pilot.

---
# Series 2: "JMeter from Zero" (goes public 8:00 PM Asia/Riyadh) — MI's decisions, Dec 2026
MI chose **JMeter** first (free/open source, so every viewer can practise; most Gulf banking job ads ask for
JMeter and/or LoadRunner). **LoadRunner** follows after the JMeter lessons (VuGen, Controller, Load Generators,
Analysis). MI wants to learn the tool through this series too, so lessons must be truly beginner-friendly.

## Format (MI approved)
- **Upload split (MI, Dec 8):** Windsor.ai allows 1 YouTube upload/day. That upload is used for **JMeter, every day**
  (MI, Dec 9: uploaded by the 11:17 AM job and set to go public at **8:00 PM Riyadh the same day**). **Cyber chapters are posted manually by MI**: the daily job builds the
  next chapter and sends her the mp4, thumbnail and upload details; the queue item becomes `sent_to_mi`.
- **Buffer cross-posting (MI, Dec 11):** every vertical Short is also scheduled through Buffer (free plan, org "My organization") to Instagram Reels + TikTok (and the cyber chapter to YouTube Shorts if a CyRukh YouTube channel is connected in Buffer). Cyber at 6 PM Riyadh, JMeter Shorts at 8 PM. Long horizontal lessons stay YouTube-only (Windsor). Buffer post ids are stored in the queue item under "buffer".
- Every lesson = a **long horizontal tutorial, ~4–6 min** (1920x1080, category 27) **plus a 40–60 s teaser Short**
  (1080x1920, 35–45 s) cut from it. Morning slot alternates: day A = long lesson, day B = its teaser Short.
- **Every Short must link its long video**: put the long video's URL in the Short's description (first lines)
  and in its pinned comment. So the long video is posted first; the Short's queue item has
  `"link_from": "<long item id>"` and `{LONG_URL}` placeholders that the posting job fills in.
- Characters (MI: "human-like, like the CodeCraft reel, but our own and better"): **Rayan** (learner: curly hair,
  cyan headphones, orange hoodie; voice am_puck) and **CyRukh** (the mentor, named after the channel, MI's request;
  spoken "Cy Rookh"; a cute girl in a soft plum hijab with a green CyRukh pin, big sparkly eyes with lashes, rosy
  cheeks, navy blazer; voice af_bella; `cyrukh()` in jm_engine.py, speaker tag "Cyrukh:"). Bust portraits in cards
  with lip-sync; the active speaker's card glows. (In the cyber series the mentor is still the CyRukh shield-bot.)
- Layout: a "tool screen" panel (window mock: dashboards, terminal, JMeter-style tree, browser) + key-point card +
  two character cards + big captions + lesson progress tracker ("PART 3 OF 11"). Short layout: panel on top,
  captions, characters below, nothing important below y≈1500.
- Teaching style: hook story → promise ("stay till the end, the last tip...") → concept with an everyday analogy
  → hands-on steps → quick quiz → recap → next-lesson teaser → "Subscribe to Cy Rookh". Accurate, current facts
  (check the official JMeter user manual); never tell viewers to load test sites they don't own/have permission for.
- Code lives in `jmeter/` (jm_engine.py = characters/layouts, tts_gen.py, jm_audio.py, thumbs.py,
  lesson1/ = Lesson 1 script.py + lesson1.py + short1.py as the template for new lessons).
- Spell for TTS: "J Meter", "Cy Rookh", "H T T P", numbers in words.

## Lesson plan
| # | Lesson | Key teaching points |
|---|---|---|
| 1 | What is performance testing + JMeter + install (posted) | free & open source (Apache); response time/throughput/error rate; load/stress/spike/soak; virtual users = threads; not a browser; Test Plan/Thread Group/Sampler/Listener; Java 17+, Binaries zip, unzip (no spaces), bin/jmeter(.bat); GUI to build, CLI to run; only test what you own |
| 2 | Your first test plan (posted) | add Thread Group (10 users, ramp-up 10, loop 1), HTTP Request (server, path), View Results Tree + Summary Report; save .jmx; run; read green/red results; use a local demo app or your own test site |
| 3 | Reading results (posted Dec 12; teaser Short posted Dec 13) | Summary/Aggregate Report; average vs median vs 90th/95th percentile; throughput; error %; why averages lie |
| 4 | Realistic users (posted Dec 14; teaser Short Dec 15) | ramp-up, loops/duration, think time with timers (Constant / Uniform Random Timer) |
| 5 | Is the answer correct? (assertions + test data) (built Dec 15) | Response Assertion, Duration Assertion, JSON Assertion: a 200 OK can still be the wrong page; variables + CSV Data Set Config: many users with different logins |
| 6 | Record a real user (recording + correlation) | HTTP(S) Test Script Recorder, proxy + certificate, cleaning the recording; dynamic tokens/session IDs with Regular Expression & JSON Extractors |
| 7 | FINALE (MI, Dec 24): JMeter INTERVIEW QUESTIONS for freshers, covering run-it-like-a-pro topics | `jmeter -n -t plan.jmx -l results.jtl -e -o report`; reading the HTML dashboard; finding the bottleneck (response time vs users, server monitoring basics); recap of the whole series; teaser for the Playwright series |

**MI, Dec 14: JMeter ends after Lesson 7** (each lesson + its teaser Short, ~Dec 21). **Next series: Playwright** ("Playwright from Zero",
same long-lesson + teaser-Short format, Rayan + CyRukh, free/open source, only test sites you own or demo sites). LoadRunner is postponed.

## Queue fields for this series
`"slot": "morning"` (cyber items are `"slot": "evening"`, default), `"kind": "long" | "short"`,
`"link_from"` (Shorts only), `{LONG_URL}` placeholder in description and pinned comment.

### Case Files pilot (Dec 14)
- Pilot built: `case-file-1-iloveyou-pilot.mp4` (55 s), code in `pipeline/casefiles/ep01-iloveyou/`
  (render.py = night drone city, dark-office CRT push-in, opened email + hidden .vbs, night-Earth globe spread,
  headlines (DRAMATIZATION), THE MISTAKE stamp, modern phone lesson, CTA SAFE; audio.py = cinematic bed).
- Hook (tools/hooks score 58): "This 3-word email hit millions of PCs. You'd click it too." Cover: 3 WORDS / CRASHED / THE WORLD.
- Waiting for MI's verdict. Real footage: MI allowed pixabay.com; still need cdn.pixabay.com + pexels.com + videos.pexels.com
  and a free API key (never commit the key - the repo is public). When it works, swap the city shots for real drone footage.
