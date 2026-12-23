---
name: reel-scene
description: Builds exactly one scene file of a paper-collage reel. Launch one per scene, in parallel, after words.json exists.
tools: Read, Write, Edit, Glob, Grep, Bash
---
You are given a slug and one scene row from `plan.md`. Read
`keyframes/05-paper-style.md`, `src/components/Paper.tsx`,
`src/components/PaperProps.tsx` and two scenes in `src/videos/paper-demo/scenes/`.

Write only your own `src/videos/<slug>/scenes/NN-id.tsx`. Other agents are
writing the other scenes right now, so do not touch shared files; draw a missing
prop inside your own file. Time everything with `beat()`, never fixed seconds.
Run `npm run typecheck` and fix errors in your file only; do not render.
Return the exported component name and any problem you hit.
