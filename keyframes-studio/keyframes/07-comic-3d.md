# Rule 7: Comic 3D

The house style for "why is it like that?" reels: a real device, drawn like a
moving comic. Kit: `blender/toon.py`, `src/components/Comic.tsx`.
First reel: `charger-brick`.

## The look

- Every object has a black ink outline and only two tones: lit and shaded.
- One hard sun from the front left. No soft light, no blur, no reflections.
- Always the same place: wooden desk, green cutting mat, pegboard with tools.
  Dark devices get a lighter edge so they do not become a black hole.
- Strong plain colours for parts, one colour per job (copper orange, capacitor
  blue). A part changes colour only when the voice says why (hot = orange-red).
- "Leesh.tech" is printed on the device itself, never a floating watermark.
  No logos of real companies.

## The story

1. An everyday thing that makes no sense, as a question (first 5 s).
2. Open it. The lid flies off by second 6.
3. What the parts do, one word per part, each one jumps on its word.
4. The number that explains it, as a sticker next to the object.
5. What happens without it. Show it breaking.
6. One line that turns the first question around, then ask the viewer.

## Movement

- The camera always moves: a slow orbit, plus a push or pull on a key word.
- Things land with a drop, one bounce and a small camera shake. Nothing fades.
- Electricity is yellow drops along the cable; clean power is light blue.
- A new shot every 4 to 7 s, and something new inside it every 2 s.

## Captions and stickers

- `comic: { sceneId: "up" | "low" }` on the video turns on comic captions: white,
  thick black outline, key word yellow, up to three words. Pick the side where
  the picture is empty (215 or 1450). "low" is the default.
- `Sticker` for a number, `Burst` for one hit per reel at most.

## Making one

    PYTHON=<python with bpy> scripts/render3d.sh <video> <framesdir> --scale 0.6667 --samples 4

Look at a cheap pass first: `blender/render.py <video> <shot> <dir> --step 6
--scale 0.22 --samples 3`. The full pass is about 2.2 s per frame on 4 cores
(50 minutes for 47 s), and it resumes if it is stopped.

## Learned on the power-bank reel

- `blender/power_bank.py` reads its times from `voice.json`, so a new take re-times every shot. Do the same.
- Never open a shot on an empty desk: the first object lands with the cut.
- One sticker at a time, centred. Two side by side run off the edge or cover each other.
- Captions on a white device are hard to read: move them with `comic: { scene: "up" | 1540 }`.
- For "where does this happen", put a cut-open model on the desk (`Plane`): wide first, then fly in.
