# Sound reference

The person sent a reel on 24 Dec 2026 listing ten CapCut effects "as a reference for later". Use this palette from now on.
`sfx/` holds our own versions, made by `make_sfx.py`; the original recordings are not copied. `build.py` takes a cue name
from `sfx/` first, then from `keyframes-studio/public/sfx` (whoosh, pop, tick, hit, snip, beat).
If the person edits in CapCut, the names below are what to search for there (the last letters are cut off in their video;
a gem in the list marks a paid CapCut Pro sound: Metallic Riser and Cinematic Whoosh H...).

| our name | CapCut name | what it is, from the clip | use it for |
|---|---|---|---|
| `swish` | The sound that deals wit... | 0.4 s of airy noise | a scene sliding in |
| `click` | click (camera shutter sou... | 0.1 s dry click | a small label or button |
| `flash` | Camera flash sound(240... | click, low thump, 1 s tail | a picture or number shown at once |
| `shutter` | Camera shutter sound (a... | two clicks, 0.2 s | photo to photo |
| `select` | Enter / Click / Select... | bell near 1.3 kHz, 0.8 s | a choice, a tick, the follow button |
| `bigwhoosh` | swish_whoosh (large... | deep swell, 0.8 s, loudest in the middle | the turn of the story |
| `keen` | Keen (a bad feeling ... | thin high tones that grow, 1.2 s | a warning or a doubt |
| `riser` | Metallic Riser | metal and noise climbing, 1.4 s | just before the reveal |
| `whooshhit` | Cinematic Whoosh H... | 0.5 s rush into a deep hit | the reveal itself |
| `impact` | Impact sound | deep hit with a long tail | the hook, or the key number |

Rules: a transition sound on scene changes, at most two or three suspense sounds in a reel, never over an important word.
`riser` starts about 1.6 s before the reveal, `keen` 1.5 s, and the hit inside `whooshhit` lands 0.55 s after its start.
Volumes in `spec.json`: transitions 0.2-0.3, suspense 0.25-0.4.
