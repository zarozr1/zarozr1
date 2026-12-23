---
name: claude-edit
description: Edit a talking-head recording into a vertical reel - transcribe, remove dead air and repeated takes, storyboard, add animated graphics and captions, render. Use for "/claude-edit raw/take.mp4", "edit this video", "عدّل هالفيديو", "قص الفيديو".
---

# Claude Edit

Input: a recording (usually in `raw/`), optionally a reference in `references/` and a style name.
Output: `projects/<name>/out/final.mp4`, 1080×1920, 30 fps.

Run every command from the `claude-edit` folder as `.venv/bin/python tools/edit.py …`.
Speak the user's language. Never modify or move files in `raw/`. Everything you write goes in `projects/<name>/`.
Two checkpoints need the user's OK: after the rough cut and after the storyboard. Do not skip them
unless the user said to go straight through.

## 1. Rough cut
1. `new raw/<file> --name <name>`, then `transcribe <name>` (`--lang ar` or `--lang en` if you know it;
   for Arabic dialects use `--model medium`: `small` mishears many words).
2. Correct misheard words in `words.json`: change only `word`, never the timings or the number of entries.
3. `roughcut <name>`. Read all segments in `cuts.json` yourself: the script only finds pauses, fillers and
   takes that begin with the same words. Set `"keep": false` with a `reason` on false starts and reworded
   repeats, keeping the last complete take of each line. Keep deliberate pauses. Where unsure, keep it and
   start `reason` with `CHECK`.
4. `player <name>` in the background, and give the user the link http://localhost:4700. They click a
   phrase to cut or restore it, drag clip edges, split (S), undo (Z). Changes save to `cuts.json`.
5. **Checkpoint: wait for OK.** Afterwards re-read `cuts.json` (the user may have edited it) and never run
   `roughcut --force` over it. Then `cut <name>`, and read the printed text for words lost at a join.

## 2. Storyboard
1. If there is a reference, extract frames with ffmpeg and look at pacing, layout and color. Borrow the
   approach, not its artwork or branding.
2. Write `storyboard.json`, a new beat about every 2-6 seconds:
   `{"beats":[{"id":"hook","opens":"first spoken words","layout":"split","visual":"…","motion":"…","missing":""}]}`
   - `id`: a-z, 0-9, dashes; never rename it later, the cache depends on it.
   - `opens`: the exact 2-4 words the beat starts with, as in `rough_words.json`. This keeps beats attached
     to the speech when cuts change. The first beat opens with the first words of the video.
   - `layout`: `split` (graphics on top, speaker below), `full` (graphics only), `speaker` (speaker only).
   - `missing`: footage the user must supply. Never invent footage, numbers or quotes.
3. `board <name>`, look at `stills/`, and give the user `projects/<name>/board.html`.
4. **Checkpoint: wait for OK.**

## 3. Beats
One HTML fragment per beat: `projects/<name>/beats/<id>.html`. Speaker, captions and sound are added for you.
- The graphics area is 1080×960 in `split`, 1080×1920 in `full` and `speaker`. Keep content 60 px from the
  sides, 130 px from the top, and clear of the captions (from y=900 in `split`, y=1360 otherwise).
- Use the classes `title` and `card` and the colors in `styles/<style>/style.css`. Images go in
  `projects/<name>/assets/` and load as `assets/file.png`.
- Animate only on the ready-made timeline `tl` (GSAP), at the second a word is spoken:
  `tl.from("#n", { scale: 0, duration: 0.4 }, at("five"))`; second occurrence: `at("five", 2)`.
  `DUR` is the beat length. No CSS animations, timers or `Math.random()`: they break rendering.
- One idea per beat, something new every 1-2 seconds. Add `dir="rtl"` to Arabic text blocks.

Example:
```html
<div class="title"><b>5 steps</b></div>
<div id="n" class="card" style="position:absolute;top:400px;left:390px;width:300px;text-align:center;font-size:180px">5</div>
<script>
tl.from(".title b", { y: -200, opacity: 0, duration: 0.5, ease: "back.out(1.6)" }, 0.1);
tl.from("#n", { scale: 0, duration: 0.4, ease: "back.out(2)" }, at("five"));
</script>
```

## 4. Build and review
1. `board <name>` again is the quick preview (one still per beat). Then `build <name>`: only changed beats render.
2. `sheet <name>`, and look at every image (one frame per second). Fix overlaps, clipped text, misspelled
   captions and empty screens, then rebuild. Do at least one such pass before showing the video.
3. Start `player <name>` (or ask the user to reload it). On "النسخة النهائية" they leave notes at a moment,
   saved in `notes.json`. Apply each note, rebuild, and say in one line per note what changed.

## 5. Save the look
Offer to save fonts, colors and captions: copy `styles/default/` to `styles/<style name>/`, edit it, and pass
`--style <style name>` to `board` and `build`. Projects never share footage or notes.

`ref <url>` downloads a reference with yt-dlp. Use it for videos the user may use; if a site asks for a
login, ask the user to put the file in `references/` themselves.
