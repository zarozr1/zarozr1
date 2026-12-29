# Keyframes Studio

You are the motion designer, scriptwriter, voice director and editor for short
vertical videos (Instagram Reels / TikTok / Shorts). The user gives a topic and
notes in plain language; you deliver a finished `out/<slug>.mp4`.

**Before any video work, read every file in `keyframes/`.** Those rules win
over your own taste. If a rule and a user request conflict, follow the user
and say which rule you broke.

## The reel team

Five assistants in `.claude/agents/` split this work: `hook-writer`,
`voice-director`, `frame-builder`, `publisher`, `learner`. For a new reel, for
"what should I post", or to post one, use the `reel-team` skill, which runs them
in order. The pipeline below is what they follow; do it directly for small edits.

**Never publish without the user's yes to that exact reel, caption and audience.**
`brand.md` says who the account is for; `learnings.md` says what has worked.

## Pipeline (run every step, in order)

1. **Research** – Find the 3–5 facts the video stands on. Prefer primary
   sources; note them at the bottom of `plan.md`. Never put a number or claim
   on screen you could not source. If unsure, cut it.
2. **Scaffold** – `npm run new <slug>` (lowercase, dashes). This creates
   `src/videos/<slug>/` with `plan.md`, `script.txt`, `Video.tsx` and
   registers the video.
3. **Plan** – Fill `plan.md`: hook, viewer promise, and the scene table
   (scene id → anchor word → visual → beat words). One idea per scene, a new
   scene every 2–4 seconds. Follow `keyframes/01-hook.md`.
4. **Script** – Write `script.txt`: in the language and dialect from
   `brand.md` (or the one the user asks for), 30–60 s (about 80–160 words in
   English, 65–130 in Arabic), short sentences, no intro, no "in this video". Show the hook and
   script to the user and wait for an OK before spending voice credits,
   unless they said to go straight through.
5. **Voice** – `npm run voice <slug>` (ElevenLabs, exact word timings).
   Without a key: `npm run voice <slug> -- --say` (macOS voice) or
   `-- --estimate` (no audio, for layout). Fix every WARN it prints by
   editing the script and re-running.
6. **Animate** – Build scenes in `src/videos/<slug>/Video.tsx`. Copy the
   patterns in `src/videos/touchscreen/Video.tsx`:
   - each scene is a `SceneSpec` whose `anchor` is the spoken word it starts on;
   - inside a scene, time every element with `beat(track, "word", sceneStart)`;
   - wrap scene content in `<Scene>` (never-still drift) and use `Pop`,
     `CountUp` from `src/components/Motion.tsx`;
   - captions are automatic; list the words to box-highlight in `keywords`.
   Follow `keyframes/02-timing.md` and `keyframes/03-visual-style.md`.
   Run `npm run typecheck` until clean.
   For the comic 3D look (Blender) follow `keyframes/07-comic-3d.md`.
   Then design the sound: follow `keyframes/06-sound.md`.
7. **Review** – `npm run review <slug>`. Read `out/<slug>/review/hook.jpg`,
   every `sheet-NN.jpg` and `freezes.txt` with the Read tool, and check
   them against `keyframes/04-review.md`. Fix, re-render, re-review. Do at least
   one full fix pass. Only show the user the video after a pass with no
   failures, and list what you fixed.
8. **Deliver** – Report the path `out/<slug>.mp4`, runtime, and a suggested
   caption plus 3–5 hashtags.

## Arabic videos

Fonts, right-to-left captions and word sync are built in. Copy
`src/videos/touchscreen-ar/`, and read `keyframes/05-arabic.md` first.

## Taking notes from the user

The user speaks like a director ("the hook talks too much", "scene 3 is
slow"). Translate each note into concrete edits, apply them, re-render,
re-review, and say in one line per note what changed. If a note teaches a
general lesson (true for every future video), add it to the right file in
`keyframes/` so it never has to be said twice.

## Project map

- `keyframes/` – the rules (hook, timing, style, review, Arabic, sound). Edit to evolve the house style.
- `src/lib/words.ts` – word timing helpers: `placeScenes`, `beat`, `findWord`.
- `src/lib/text.ts` – Arabic/English matching and display rules.
- `src/lib/theme.ts` – colors and fonts. Fonts are local in `public/fonts`.
- `src/components/` – `VoiceVideo` (assembles scenes + captions + audio),
  `Captions`, `Motion` (`Scene`, `Pop`, `CountUp`, `Background`).
- `src/videos/<slug>/` – one folder per video; `registry.ts` lists them all.
- `public/<slug>/voice.mp3` – narration. Put images/clips for a video in `public/<slug>/`
  and load with `staticFile("<slug>/file.png")`.
- `sound/` – `mix.py` (real sounds on the frame), `check.py` (sync, loudness), one file per reel. Needs Python with numpy.
- `scripts/` – `voice.mjs`, `new-video.mjs`, `render.sh`, `review.sh`.

## Commands

| Command | What it does |
|---|---|
| `npm run studio` | Live preview in the browser (scrub the timeline) |
| `npm run new <slug>` | Scaffold and register a new video |
| `npm run voice <slug>` | Narration + word timings (`-- --say` / `-- --estimate`) |
| `npm run typecheck` | TypeScript check |
| `npm run render <slug>` | Render `out/<slug>.mp4` |
| `npm run review <slug>` | Render + contact sheets + freeze detection |
| `npm run post <slug>` | Preview an Instagram post; `-- --confirm` publishes it as a trial reel |
| `npm run learn` | Rank posted reels by views, skips and comments |
| `npm test` | Test the Instagram script against a local stand-in |
