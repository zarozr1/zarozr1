# Keyframes Studio

Faceless, motion-designed explainer reels made entirely by Claude Code on
your Mac. You type a topic; Claude researches it, writes the script, records
the voice, animates every scene on its spoken word, reviews the render frame
by frame, and hands you an MP4.

This rebuilds the workflow from the "35 million views, never filmed a frame"
video: one folder of motion-design rules (`keyframes/`) plus a pipeline
Claude follows (`CLAUDE.md`).

## Setup (once, about 10 minutes)

1. Copy this `keyframes-studio` folder to your Mac (e.g. `~/keyframes-studio`).
2. In Terminal:
   ```bash
   cd ~/keyframes-studio
   bash setup-mac.sh
   ```
   This installs Homebrew, Node, ffmpeg and Claude Code if missing, installs
   packages, and renders the demo to `out/touchscreen.mp4`.
3. **Voice (recommended):** create an [ElevenLabs](https://elevenlabs.io)
   account, then put your API key and a voice ID in `.env`. ElevenLabs
   returns exact per-word timestamps, which make the sync tight. Without it,
   `--say` uses the built-in macOS voice with estimated timings.

## Make a video

```bash
cd ~/keyframes-studio
claude
```
Then just talk to it:
```
> make a video on how your phone's keyboard knows what you meant to type
```
Claude shows you the hook and script first. Approve it, or say what's off
("the hook talks too much"). It then builds, reviews, and gives you
`out/<slug>.mp4`. Give notes in plain words and it re-edits. Notes that
apply to every video get written into `keyframes/` so the style improves
over time.

Preview while it works: `npm run studio` opens a live timeline in your browser.

## The reel team

Start `claude` inside this folder and type `/reel-team`, or just ask in plain
words. Five assistants do the work:

| Assistant | Job |
|---|---|
| `hook-writer` | Researches the topic, writes three hooks and the script |
| `voice-director` | Records the voice with a timestamp for every word |
| `frame-builder` | Animates every frame in code and reviews the render |
| `publisher` | Previews the post, then publishes it after you say yes |
| `learner` | Ranks your posted reels and proposes the next topics |

Fill in `brand.md` first. It stops for you twice: to pick the hook, and before
anything is published.

**Instagram setup (for `publisher` and `learner`):** you need a Business or
Creator account linked to a Facebook Page, and a Meta developer app that uses
"Instagram API with Facebook Login". Put the token and user ID in `.env`; `.env.example` lists the permissions. Posts go out as trial
reels, shown to non-followers first, if Instagram has enabled those for your
account. Share a trial reel with your followers from the Instagram app.

Nothing posts on a schedule: you approve each reel.

## Arabic videos

Set the language and dialect in `brand.md`, or just ask in Arabic:
`اعملي ريل عن ...`. Captions run right to left in the Cairo font, and scenes sync
to Arabic words. Set `ELEVENLABS_VOICE_ID` to a native Arabic voice. The example is
`src/videos/touchscreen-ar/`.

## Doing it by hand

```bash
npm run new headphones                  # scaffold src/videos/headphones/
# write src/videos/headphones/script.txt
npm run voice headphones                # ElevenLabs voice + word timings
npm run voice headphones -- --say       # free macOS voice instead
# build scenes in src/videos/headphones/Video.tsx (copy touchscreen/Video.tsx)
npm run review headphones               # render + review sheets
```

## Make it yours

- **Colors/fonts:** `src/lib/theme.ts`
- **House rules:** edit the four files in `keyframes/`. Claude reads them before every video.
- **Voice:** change `ELEVENLABS_VOICE_ID`; pick one in the ElevenLabs Voice Library.

## Costs

- Claude Pro or Max subscription (Claude Code is included).
- ElevenLabs: free tier for testing; Starter (~$5/mo) covers roughly 30 one-minute videos.
- Remotion is free for individuals and companies up to 3 people
  ([license](https://www.remotion.dev/license)).

## Notes

- The demo's `words.json` uses estimated timings and has no audio. Run
  `npm run voice touchscreen` to give it a real voice.
- View counts depend on topic, consistency and luck. This gives you the
  production half; picking topics people care about is still on you.
