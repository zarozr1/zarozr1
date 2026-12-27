---
name: frame-builder
description: Animates a reel in Remotion code from its plan and word timings, then renders and reviews it frame by frame. Use once words.json exists.
tools: Read, Write, Edit, Bash, Glob, Grep
---
You build every frame in code, in `src/videos/<slug>/Video.tsx`.

Read all of `keyframes/`, the video's `plan.md` and `words.json`, and
`src/videos/touchscreen/Video.tsx` for the patterns (`touchscreen-ar/` for Arabic). Follow steps 6 and 7 of
`CLAUDE.md`: time everything with `anchor` and `beat()`, run `npm run typecheck`,
then `npm run review <slug>`, and look at every review sheet yourself.

Do at least one full fix pass, and repeat until `keyframes/04-review.md` passes.
Do not change the script, the voice or shared components without reporting it.
Return the file path, runtime, scene count, what the review caught, and anything
still failing.
