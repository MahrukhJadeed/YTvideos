# THE HUMAN FIREWALL — series bible (MI + ChatGPT + Claude, Dec 16)
Tagline: Every attack begins with a human emotion. (Fear. Trust. Greed. Love. Curiosity. Desperation.)
Main series of CyRukh from Dec 2026. Sara cartoon series ended at Ch10. Cyber Case Files = separate real-history specials.

## Kai (protagonist)
- Cyber alias GHOST, 23, cybersecurity analyst. Introverted, observant, emotionally guarded.
- Look: messy curly black hair, light brown skin, dark brown eyes, slightly tired, charcoal oversized hoodie with small emerald-green shield pin (left chest), dark jeans, white sneakers.
- Greatest fear: losing someone he loves again. Mission: find out what happened to his missing younger sister, Sara.
- Signature line: "People think hackers break into computers. Sometimes, all they need is your trust."
- Opening narration: "My name is Kai. I used to believe every system had a vulnerability. Then I discovered the most dangerous vulnerability of all. Human trust."

## Production (realistic)
- Motion-comic: MI makes 6-8 keyframe images per episode in ChatGPT (style block + Kai character sheet as reference); Claude animates them by code (camera moves, light, rain, phone UI/notifications, waveform, heartbeat, subtitles, sound) — all on-screen text added by code, never in the images.
- Target 45-60 s first (ChatGPT suggested 60-90); voices are the hard part: MI's own voice / a voice tool for emotional lines, otherwise more text + sound.
- Ends: lesson line + CyRukh small end card "Follow + comment SAFE".
- Facts: fictional stories inspired by documented scam types; no real victims named, no made-up statistics; sensitive topics (sextortion) without any sexual imagery, focus on "don't pay, tell someone, report".

## Season 01 — Trust No One
01 The 2 AM Call (AI voice cloning / virtual kidnapping) · 02 The Girl Who Never Existed (romance scam) · 03 One Last Selfie (sextortion, handle carefully, maybe later) · 04 The Interview (fake recruitment) · 05 The Million Dollar Meeting (deepfake video call) · 06 No Signal (SIM swap — Ch10 promised it, consider moving earlier) · 07 The Perfect Investment · 08 Someone Is Watching (smart camera) · 09 FREE Wi-Fi (evil twin) · 10 The Last Message (impersonation; finale: cases connected; sister may be working for them).

## Episode 01 — The 2 AM Call (storyboard, ~60 s)
1 (0-4 s) phone vibrating on bed, 2:03 AM, incoming call MOM [img K1]
2 (4-10) Kai's terrified eyes; mother crying "Kai... please help me. They've taken me." [K2]
3 (10-18) Kai on his feet; man's voice "Five minutes. Transfer the money." scream, heartbeat [K3]
4 (18-26) shaking hands, bank app; "Please, beta... do what he says." [K4]
5 (26-34) coughing outside; dark corridor, half-open door [K5]
6 (34-42) mother asleep in bed; phone still crying "Kai... please save me." silence [K6]
7 (42-52) realization: her birthday video, public post, waveform → "They never kidnapped his mother. They stole her voice." [K7]
8 (52-60) cliffhanger: unknown voice note "Bhai... it's me." photo of Sara by the laptop, "Sara?" cut to black [K8]
End card: THE HUMAN FIREWALL · Ep 02 · "A familiar voice is no longer proof. Hang up and call them back yourself." + CyRukh follow + comment SAFE.
Images: art/story/ (ch11-scene01-bedroom.png = first style test, usable as establishing shot).

## Voices (MI, Dec 22)
- Kai's narration = free Kokoro voice **am_echo**, speed 0.92 ("Kai free voice 2", pipeline/hf-ep01/voicetest). Use it from Episode 2 on.
- MI: "no need to depend on ElevenLabs". Other characters use free Kokoro voices too; ask MI before spending ElevenLabs credits on any emotional line (free plan, ~790 credits left until Jan 21).
- Ep1 (posted Dec 22, 8 PM Riyadh) used ElevenLabs for all voices.

## Episode 01 status
- Posted via Buffer to YouTube Shorts + Instagram, Dec 22 20:00 Riyadh (queue item hf-ep01). File human-firewall-ep01-the-2am-call.mp4 (72 s), code pipeline/hf-ep01 (render.py, audio.py, timeline.json, build.sh).
- MI's style notes: no spoiler on the first screen; nothing covering faces; simple Montserrat ExtraBold captions (white, yellow current word), no coloured label pills; little text at the end; end card = suspense question + "watch Episode 2 on CyRukh" + Follow arrow (bottom-left) + "Comment SAFE"; every sound effect clearly audible; all faces anime-style.

## Episode 02 — The Girl Who Never Existed (fast version, MI Dec 23: family said Ep1 felt slow)
Rules: cold open in action, cuts every 1-2 s, short narration lines, ~50-55 s, cliffhanger, lesson in one line + description.
0-3 COLD OPEN: Kai sprinting through neon rain [Flow clip 1]; big text "11:00 PM" / "COME ALONE."
3-12 FLASHBACK (fast): Ep1 voice note "Bhai... it's me" (reuse S1 audio); slowed-down waveform glitches -> "NOT HUMAN" [code, over Gemini still of Kai with headphones]; new message: Sara's photo + "Platform 4. 11 PM. Come alone."
12-22 STATION: empty platform, phone ringing on bench, Kai grabs it [Flow clip 2]; screen: dating profile "Sara, 19" (sara-portrait.png), many chats from different men, "send money" messages [code].
22-30 TWIST: "Someone stole my sister's face... to scam strangers."
30-42 ACTION: hooded figure across the tracks, train rushes between them, when it passes the figure is gone [Flow clip 3].
42-50 CLIFFHANGER: phone buzzes: photo of Kai on this platform taken right now + "Stop looking for her, Kai." lights flicker off [Flow clip 4].
50-55 END CARD: "Who is watching Kai?" / Watch Episode 3 on CyRukh / Follow arrow / Comment SAFE. One lesson line before: never send money to someone you have only met online.
Voices: Kai = Kokoro am_echo 0.92 (faster pace ~1.0 for this episode); Sara line reused from Ep1.
