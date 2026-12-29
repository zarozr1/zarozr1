# Sound

Every reel gets its own sound design. One whoosh repeated on each cut is not
sound design; it is what makes a video feel machine-made. The method comes from
a reel the user sent: real sounds, on the exact frame, then a check by ear.

## 1. Find real sounds

- Use recordings, not generated effects. `public/sfx/real/` has a first set, all CC0.
- More: Openverse (`https://api.openverse.org/v1/audio/?q=whoosh&license=cc0,by`).
  Without an account it allows about 10 searches a day, so plan them; when it
  answers 429, wait. Take CC0 first. CC BY needs a credit in the caption.
- Never use non-commercial sounds: the account earns money.
- Write every new file's author and link in `public/sfx/real/CREDITS.md`, and its
  sync point in `sync.json`: the peak of a whoosh, the attack of a hit.

## 2. Put them on the frame

- One file per reel, `sound/<video>.py`; make it with `python sound/mix.py <video> <voice>`
  and name the result in the video's `effects`.
- List what moves first, then give each movement one sound. No movement, no sound.
- The sync point goes on the frame, not the start of the file.
- Times come from the spoken words and from the Blender shot, never by eye.
- Never the same file twice in a row at the same speed and side.
- Let it breathe: drop the sound just before or on the question. Silence is an effect.
- No recording that fits? Make it in code, driven by the picture (the drone's motors
  follow the speed of the propellers).

## 3. Check it

- `python sound/check.py out/<id>.mp4 <slug> <voice>` after every render: sync to the
  cuts, voice clear of the effects, about -15 LUFS, no clipping. Fix every problem.
- Only the effects changed? `scripts/remix.sh <id> <slug> <voice>` puts them on the finished video in seconds.
- It measures, it does not have taste. A person listens before publishing.
