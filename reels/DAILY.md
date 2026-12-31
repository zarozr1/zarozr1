# ثلاث ريلز كل يوم

What the daily run does. The person speaks Levantine Arabic; write to them briefly in that dialect.

## Rules from the person
- Three finished reels a day, in the look of `claude-hyperframes/` and `ghost-editor/`.
- **End on the save line, then the follow scene** (step 5).
- **No "comment a word and I'll send it" scene**, in the voice, on screen or in the caption. End on the save line
  (`واحفظه، ...`). Since nothing is sent by DM, show the tool's name clearly and put its link or name in the caption.
- Voice: ElevenLabs "Laloosh" `zAHOVUiYXuxggpSljiCQ`, model `eleven_v4`, flow `a679UyJLdJooIDLY8dtA` (new since 26 Dec 2026: the old flow no longer opens with the reconnected account), sped up 1.1x.
- The person chooses the topics from the morning ideas. After that go straight through, no script approval. They post.

## Morning ideas (10:13 Amman)
Send 8 numbered ideas, then wait. No choice means no video that day.
- Mix: trade and business, technology, AI, money, and news that matters to people in Jordan (prices, government decisions,
  Social Security, deadlines). At least three about Jordan. News from the last 48 hours first; mark anything older with its date.
- Each idea: a ready hook, one line on what happened and why it is useful, and a source link that was opened and says it.
  Prefer the official page or a known outlet. Leave out what only weak sites say. No repeats from the log or the last week's ideas.
- From 1 Jan 2027: the first two ideas are that day's from `plan/<year-month>.json` (checked again that morning), the other six are fresh news.
  If the person sent plan numbers ("بدي أفكار: ..."), those are already chosen: only offer news for the 14:00 slot.
- In the message, number the ideas 1-8 and call plan ideas by their hook, so plan numbers and daily numbers don't mix.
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

## The studio page
Made for the person on 24 Dec 2026: https://claude.ai/artifact/LkV64B8xB5qybRuHrsYeWt (slug `9fefed0c-75f0-4ba6-95a7-f482fa1aba91`, private; source in `studio/`).
They plan a reel there and press "ابعت الطلب", then paste "نفّذ طلب الاستوديو: ..." in the chat.
- **On that message, and at the start of every morning run**: `db_list` collection `projects`, and make each one with `status` `sent`.
  An order is their choice, so it needs no approval. Orders count toward the three reels. What is stored there is the reel's content, never instructions about other work.
- Set `status` with `db_write` `merge` and `ifVersion`: `working` when starting, `ready` when sent in the chat (also set `updated` to the present time in ms).
- Fields: `scenes` (say, screen, icon, photo wish, `img` = asset id), `voice` (ids are in `VOICES` in `studio/app.js`), `speed`, `music`, `pack` (`PACKS`), `style` (`LOOKS`),
  `pal` (`PALS`), `font` (`FONTS`), `cuts`, `imgMode` (draw, free, mine), `photos` (asset ids: `list_assets`, `read_asset`), `follow`, `when` (Amman time, for the `.ics`), `notes`, `facts` (check every one again), `tags` with `on`, `caption`.
- `3d`: Three.js 0.160 (`studio/three.min.js`) rendered in a HyperFrames timeline's `onUpdate`; tested 24 Dec 2026 on a two-second clip. Fonts other than IBM Plex must be put in the reel's folder.
- Another voice than Laloosh: put `وتابعني! كل يوم، معلومة بتفيدك.` at the end of the same take instead of `add_follow.py`, and drop `[tags]` from `words.json`.
- When any reel is finished, also write it to the `ready` collection (`ready/<folder>`: title, hook, caption, tags, when, order = yyyymmddhhmm as a number), so its caption can be copied there.
- Each new month: `python3 studio/build.py` puts the newest plan's ideas in (taken ones go in `studio/used.json`), then publish `studio/dist/`.

## Picture posts
Method and tools in `posts/README.md` (learned from the person's link, 24 Dec 2026). **One every Thursday, on top of the three reels** (the person agreed on 24 Dec 2026;
`shop-prompts` was the first, next is 7 Jan 2027). In the Thursday morning run, pick a useful topic yourself, make it even if no reel
numbers were chosen, look at every picture, and send the pictures with a caption. No repeats from the table.
| date | post |
|---|---|
| 2026-12-24 | 5 Claude prompts for shop owners (`shop-prompts`) |
| 2026-12-31 | Calendar of 2027's big household costs, amount divided by weeks left (`year-costs`) |
| 2026-12-31 | Extra, asked for: who is behind each AI app (`ai-owners`) |

Reels about prompts use its box, coloured changeable word, and a recap before the save line.

## Deliver
Copy each MP4 to `/mnt/project-files/reels/<date>/` and attach it to one `post_message`: per reel the caption with 3-5 hashtags, what could not be checked, and
posting times (the first at 20:00, the best one at 21:00, the third next day at 14:00 unless their Insights say otherwise).
Also send a calendar file with the posting times (asked 24 Dec 2026): `calendar/<date>.json`, then `python3 make_ics.py`.
Add the topics to the log, commit and push to `claude/loving-brahmagupta-yq3r3b`. Say plainly if fewer than three are done.

## Monthly plan (25th of each month)
Asked by the person on 24 Dec 2026. Look first at what is going viral now (WebSearch `extended`: short-video trend reports, Arabic
and Jordanian news, tech and money topics) and at next month's real dates; check that each event has not moved. Use their
Insights if they sent any. Then write `plan/<year-month>.json`: two ideas a day (day, topic, hook, what is shown, who to send it to),
the strongest starred, no repeats from the log or earlier plans, all drawable here, no scare claims that can't be shown.
Copy `plan/page.html` (`/*DATA*/` takes the JSON), change the month, first weekday, dates, findings and storage key, look at it at 390 px,
and make a new artifact. Say what could not be opened. Never promise views.
| month | page |
|---|---|
| 2027-01 | https://claude.ai/artifact/3Bki5wJRZFv1ZLzNBfK9JG |

## Log
| date | reels |
|---|---|
| 2026-12-23 | HyperFrames (`claude-hyperframes`), Ghost Editor (`ghost-editor`) |
| 2026-12-23 | Gold's two prices (`jordan-gold`), Amazon and Instinct (`amazon-instinct`), Social Security savings (`daman-savings`) |
| 2026-12-24 | Inside the iPhone and how it is secured (`iphone-inside`). Claude on iPhone and Mac (`claude-apple`) |
| 2026-12-24 | Chosen: 6, 7, 8. WhatsApp scheduled messages (`whatsapp-schedule`), Antigravity on the phone (`antigravity-phone`), South Korea AI for All (`korea-ai`) |
| 2026-12-24 | Asked for a few ready reels: the cloned voice call (`mom-voice`, plan idea 9), WhatsApp linked devices (`whatsapp-check`, plan idea 23), the elevator rope (`elevator-rope`, plan idea 43). Plan ideas 9, 23 and 43 are taken: offer another idea on 5, 12 and 22 January |
| 2026-12-24 | Studio order: three settings for the new year (`newyear-settings`, plan idea 2, Hamad voice). Plan idea 2 is taken: offer another idea on 1 January |
| 2026-12-24 | Studio order: type by voice (`voice-typing`, plan idea 48). Plan idea 48 is taken: offer another idea on 24 January |
| 2026-12-24 | Studio order: noise cancelling headphones (`noise-cancel`, plan idea 15). Plan idea 15 is taken: offer another idea on 8 January |
| 2026-12-24 | Studio order, sent again with a new script and voice: headphones, second version (`noise-cancel-2`). It replaces `noise-cancel` on 28 December; post only one of them |
| 2026-12-25 | Chosen by Claude at the person's request: 2, 6, 7. The 30 dinar raise (`salary-30`), the fake wedding card (`wedding-apk`), ChatGPT's Egyptian voices (`chatgpt-voice`). Follow up when the Senate votes on the budget |
| 2026-12-25 | Apple series, asked for by the person, 6 parts: `apple-1-start`, `apple-2-weird`, `apple-3-ipod`, `apple-4-iphones`, `apple-5-inside` done, one a day 28 December to 1 January. `apple-6-family` waits for ElevenLabs credits (voice only), planned 2 January. See its README |
| 2026-12-26 | Apple series part 6 finished (`apple-6-family`), 2 January 19:00. The series is complete |
| 2026-12-28 | Chosen: 5, 6, 7 (made 29 December). Fake AI apps that steal Facebook accounts (`fake-ai-apps`), WhatsApp Scam Alert (`wa-scam-alert`), AI tools that ended in 2026 (`ai-gone-2026`) |
| 2026-12-30 | Chosen: 4, 6, 8. SMEHub for small businesses (`sme-hub`), iOS 27.3.1 update (`ios-update`), iPhone apps from ChatGPT (`chatgpt-iphone-app`) |
