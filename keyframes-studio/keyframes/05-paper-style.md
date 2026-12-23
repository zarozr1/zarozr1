# Rule 5: Paper-collage look (only for `look: "paper"`)

Overrides rule 3 (canvas, palette, typography). Rules 1, 2 and 4 still apply.

## The recipe, per scene (1.2–2.5 s)

1. Paper whips in, blurred, on the anchor word (`<PaperScene>`).
2. One prop slaps down and wobbles to rest (`<Cutout>`).
3. Small ink words appear as they are spoken; the **hero** word lands huge in
   the accent colour (`<PaperLine hero="...">`).
4. The prop **reacts on the hero word**: photo gets cut, TV dies, sand runs out.
5. Everything whips out in the last 9 frames.

## Must

- One prop per scene, 45–75% of frame width, centre y 1050–1250. Text sits at y 260–750.
- The prop is a literal metaphor for the line ("3 hours" → hourglass).
- Everything monochrome except one accent part. One accent for the whole video.
- One hero phrase per scene, 1–2 words. It must be spoken in that scene.
- Never animate Arabic letter by letter; it breaks the joining. Whole words only.
- Vary `enter`: mostly `up`, some `side`, `blinds` at most twice, `flood` once, on the turn.
  A scene's `exit` direction should match the next scene's `enter`.
- Sound: `whoosh` on each whip, one of `hit`/`snip`/`pop` on the hero word. Nothing louder than the voice.

## Props

- Drawn: `Phone`, `Hourglass`, `Stopwatch`, `Television`, `Scissors`, `Polaroid`, `Laptop`.
  Add new ones to `PaperProps.tsx` in the same ink-plus-accent style.
- Photos: `npm run cutout <photo> <slug>/<name>.png`, then `<Cutout src="...">`,
  which turns them warm black and white. Use only images the user owns or has a
  licence for; no film stills, and no real people without permission.
