# The talking host

A still picture of a character that speaks a recorded voice. Nothing is sent anywhere; it runs on the CPU.

1. `clean.py <picture>`: crop, remove the app's frame and tick, fit the background (`c.png`, `bgfit.npy`).
2. Models in `m/` (LivePortrait as ONNX, MIT): `appearance_feature_extractor`, `motion_extractor`, `stitching`, `stitching_eye`,
   `stitching_lip`, `warping_spade-fix` from huggingface.co/warmshao/FasterLivePortrait (`liveportrait_onnx/`). Then `fix.py` makes `warp20.onnx`.
3. `perf.py`: the acting. Mouth shapes from the letters of each timed word, loudness from the voice, nods, brows, gaze and blinks on named words.
4. `render.py <worker> <workers>`: draws `raw/NNNN.png` at 30 fps (about 1.5 s a frame with 4 workers on 4 cores).
5. `cut.py` removes the background. `body.py` (Blender) makes the sweater.

`src/videos/ipad-mini-host/Video.tsx` puts the host in front of the scenes and says when he steps closer.
The character picture and its frames are not in this public repo: check the rights of any character before using it.
