# ثلاث ريلز كل يوم

What the daily run does. The person speaks Levantine Arabic; write to them briefly in that dialect.

## Rules from the person
- Three finished reels a day, in the look of `claude-hyperframes/` and `ghost-editor/`.
- **End on the save line, then the follow scene** (step 5).
- **No "comment a word and I'll send it" scene**, in the voice, on screen or in the caption. End on the save line
  (`واحفظه، ...`). Since nothing is sent by DM, show the tool's name clearly and put its link or name in the caption.
- Voice: ElevenLabs "Laloosh" `zAHOVUiYXuxggpSljiCQ`, model `eleven_v4`, flow `Ebb7Kc2ihnn0RxVtNTFN`, sped up 1.1x.
- The person chooses the topics from the morning ideas. After that go straight through, no script approval. They post.

## Morning ideas (10:13 Amman)
Send 8 numbered ideas, then wait. No choice means no video that day.
- Mix: trade and business, technology, AI, money, and news that matters to people in Jordan (prices, government decisions,
  Social Security, deadlines). At least three about Jordan. News from the last 48 hours first; mark anything older with its date.
- Each idea: a ready hook, one line on what happened and why it is useful, and a source link that was opened and says it.
  Prefer the official page or a known outlet. Leave out what only weak sites say. No repeats from the log or the last week's ideas.
- Recommend three and say why in a few words. Ask for three numbers.
- News is told as reported, with its date on screen. No party politics, no rumours, no advice to buy or sell; prices carry
  the day and hour. For deadlines and entitlements, check the official text before making the reel.

## Each reel
1. **Topic**: the number the person chose.
2. **Facts**: read the source again today. For a tool: its own page, price, licence, needs. Say on screen what it needs (paid plan, Mac).
   No claim without a source, no "nobody knows this" about a famous tool, no other people's clips, logos or voices.
3. **Script**: 45-60 spoken words, 20-28 s, Levantine. A hook in the first 2 seconds that names the viewer's problem or a
   result, short sentences, one idea each, last line `واحفظه، ...`. Give the three reels three different hook shapes.
4. **Voice**: one take per reel (about 300 credits). Never repeat a generation call just because it is still running: poll it.
   Then `python3 get_voice.py <generation_id> <folder> 1.1` writes `voice.mp3` and `words.json`.
5. **Scenes**: copy `ghost-editor/` (page.tmpl, spec.json, fonts, gsap, .gitignore, hyperframes.json) and draw new scenes for
   this topic: a new scene every 1-3 s, first frame already readable, every move timed to a spoken word, one accent colour
   (#4b3dff) on cream, ink and accent backgrounds. Text at least 70 px, inside x 60-1020 and y 280-1480.
   Real photos when the person asks (example `daman-savings/`): only CC0 or CC BY, never news sites or other people's pages.
   Sources that worked: PD12M metadata on Hugging Face (CC0, search captions; images on `pd12m` S3) and Wikimedia Commons
   thumbnails at standard widths (330, 960, 1920, 3840), one at a time, waiting as long as `retry-after` says. Put the credit
   for CC BY on the last scene and in the caption. Avoid recognisable faces.
   End every reel with the follow scene (the person asked for it on 24 Dec 2026): after "احفظه", `python3 add_follow.py <folder>`
   adds the ready spoken line "وتابعني! كل يوم، معلومة بتفيدك", then a last scene like `s11` in `iphone-inside/page.tmpl`
   ("Follow for more"). It costs no voice credits. Still no "comment and I'll send it".
   Sounds: pick from the palette in `SOUNDS.md` (the person's reference, 24 Dec 2026).
6. **Render**: `./make.sh <folder>`; two at a time at most. Look at `out/sheet.jpg`: no blank scene, no cut or overlapping
   text, no freeze, about -14 LUFS. Fix and render again until clean.
7. **Source note**: `<folder>/README.md` with the source links and the date read.

## Deliver
Send each MP4 with SendUserFile, then one message: per reel the caption with 3-5 hashtags, what could not be checked, and
posting times (the first at 20:00, the best one at 21:00, the third next day at 14:00 unless their Insights say otherwise).
Also send a calendar file with the posting times (asked 24 Dec 2026): `calendar/<date>.json`, then `python3 make_ics.py`.
Add the topics to the log, commit and push to `claude/loving-brahmagupta-yq3r3b`. Say plainly if fewer than three are done.

## Log
| date | reels |
|---|---|
| 2026-12-23 | HyperFrames (`claude-hyperframes`), Ghost Editor (`ghost-editor`) |
| 2026-12-23 | Gold's two prices (`jordan-gold`), Amazon and Instinct (`amazon-instinct`), Social Security savings (`daman-savings`) |
| 2026-12-24 | Inside the iPhone and how it is secured (`iphone-inside`). Claude on iPhone and Mac (`claude-apple`) |
| 2026-12-24 | Chosen: 6, 7, 8. WhatsApp scheduled messages (`whatsapp-schedule`), Antigravity on the phone (`antigravity-phone`), South Korea AI for All (`korea-ai`) |
