---
description: Make a paper-collage reel on a topic with a team of agents
argument-hint: <topic or script>
---
Make a paper-collage reel about: $ARGUMENTS

1. Pick a slug and run `npm run new <slug> -- --paper`.
2. Launch `reel-writer`. Show me the script and scene table and wait for my OK.
3. Voice: `npm run voice <slug>` if `.env` has an ElevenLabs key, otherwise ask me
   whether to use `-- --say` (Mac voice) or `-- --estimate` (no voice). For `--say`
   in Arabic set `SAY_VOICE=Majed`.
4. Launch one `reel-scene` agent per scene, all in a single message so they run in
   parallel. Give each its slug and its row of the table.
5. Assemble the scenes in `Video.tsx`, then `npm run typecheck`.
6. `npm run review <slug>`, then launch `reel-reviewer`. Fix what it finds and
   repeat until it reports no failures (at most 3 rounds, then tell me what is left).
7. Give me `out/<slug>.mp4`, the runtime, what was fixed, and a caption with 3–5 hashtags.
