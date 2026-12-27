# ليش تك: الريلز الجاي

- Voice: ElevenLabs "Laloosh - Upbeat Arabic Reels Voice" `zAHOVUiYXuxggpSljiCQ`, model `eleven_v4`, one take per reel, sped up 1.1x.
  The connector was moved to another account on 26 Dec 2026: do not reuse the old flow id, use flow `rYbwH9vZFrHrUYeFhQpa` (free plan, 10,000 credits a month; about 140-200 a reel).
- Length 15-20 s. One call to action per reel. No "comment a word and I'll send it".
- Look: `source-shared/common.js` + a scene file per reel (examples `source-apps/apps.js`, `source-heat/heat.js`),
  rendered with `source-shared/v3.js` and `mk.sh`. Words appear as they are spoken, from the word times of the voice.
  The scripts hold absolute scratch paths and need the Cairo font (npm `@fontsource/cairo`): fix the paths first.
- The spoken line "وتابعني! كل يوم، معلومة بتفيدك" already exists in `reels/follow/` on `claude/loving-brahmagupta-yq3r3b`.
- New reels: put voice.mp3 and words.json in a folder, write `<name>_s.js` (scenes), add the name to `build.py` and `audio.py`, then `bash mk2.sh <name> out.mp4`.
- Plan: https://claude.ai/artifact/AG3P98J1ygxXtnwQ7yUm4v (Claude Doc)

## Done: `leish-tech-04-slow-charge.mp4` · الأحد 27/12، 9 مساءً: الشحن بعد 80% (then the follow line)
ليش الشحن بيبطّئ بعد التمانين بالمية؟ البطارية زي الباص: وهو فاضي، الكل بيركب بسرعة. بس لما يقرب يتعبّى، كل واحد بيدوّر على محل! عشان هيك، التلفون بيخفف التيار، وبيحمي البطارية. مستعجل؟ افصله عالتمانين.

## Done: `leish-tech-05-battery-health.mp4` · الاثنين 28/12، 6 مساءً: صحة البطارية
افتح الإعدادات هلأ! كم صحة بطاريتك؟ بالآيفون: البطارية، وبعدها صحة البطارية. فوق التسعين؟ ممتازة. بين التمانين والتسعين؟ طبيعي مع العمر. تحت التمانين؟ فكّر تبدّلها. اكتبلي رقمك بالتعليقات!

## Done: `leish-tech-06-whatsapp-hd.mp4` · الثلاثاء 29/12، 6 مساءً: صور واتساب
ليش صورتك بتخرب عالواتساب؟ لأنه بيضغطها، عشان توصل أسرع. الحل؟ قبل ما تبعت، اكبس HD. وإذا بدك الصورة الأصلية، ابعتها كمستند. احفظ الطريقة!

Already done: closing apps (`leish-tech-02-apps.mp4`, planned Tuesday 29/12 at 21:00).

## Working rule (from the account owner)
When a task needs an official site that the environment blocks, ask to open that site straight away (environment update request) and wait for approval. Do not just report that it cannot be opened.
