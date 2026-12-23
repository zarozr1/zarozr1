#!/usr/bin/env python3
"""claude-edit: transcript-driven video editor. See .claude/skills/claude-edit/SKILL.md

  edit.py new raw/take.mp4 [--name x]    make projects/<name>/ (the original is never modified)
  edit.py transcribe <name>              words.json, word timings   [--model small] [--lang ar]
  edit.py roughcut <name>                cuts.json: drops pauses, fillers and repeated takes
  edit.py player <name>                  browser player: adjust cuts, read board, leave notes
  edit.py cut <name>                     rough.mp4 + rough_words.json from cuts.json
  edit.py board <name>                   check storyboard.json, write board.html with stills
  edit.py build <name> [--style default] render changed beats only, join to out/final.mp4
  edit.py sheet <name>                   out/sheet-NN.jpg, frames to check by eye
  edit.py ref <url>                      download a reference into references/ (yt-dlp)
"""
import argparse, hashlib, html, json, re, shutil, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FPS = 30
FILLERS = {"um", "uh", "uhm", "erm", "hmm", "mmm", "اه", "آه", "اممم", "امم", "ايه"}


def run(cmd, **kw):
    r = subprocess.run([str(c) for c in cmd], capture_output=True, text=True, **kw)
    if r.returncode:
        sys.exit(f"FAILED: {' '.join(map(str, cmd))[:300]}\n{(r.stderr or r.stdout)[-2500:]}")
    return r.stdout


def proj(name):
    p = ROOT / "projects" / name
    if not (p / "project.json").exists():
        sys.exit(f"No project '{name}'. Run: edit.py new raw/<video> --name {name}")
    return p


def load(p):
    if not p.exists():
        sys.exit(f"Missing {p.relative_to(ROOT)}; run the earlier step first.")
    return json.loads(p.read_text("utf8"))


def save(p, data):
    p.parent.mkdir(parents=True, exist_ok=True)
    tmp = p.with_suffix(p.suffix + ".tmp")
    tmp.write_text(json.dumps(data, ensure_ascii=False, indent=1), "utf8")
    tmp.replace(p)


def duration(f):
    return float(run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]))


def clean(w):
    return re.sub(r"[^\w']|_|[\u0640\u064b-\u0652]", "", w.lower())


def frame(t):
    return round(t * FPS) / FPS


# ---------------------------------------------------------------- steps 1-2

def cmd_new(a):
    src = Path(a.video).resolve()
    if not src.exists():
        sys.exit(f"No such file: {src}")
    name = a.name or re.sub(r"[^a-z0-9]+", "-", src.stem.lower()).strip("-") or "video"
    p = ROOT / "projects" / name
    if (p / "project.json").exists():
        sys.exit(f"projects/{name} already exists; pick another --name.")
    save(p / "project.json", {"source": str(src), "duration": duration(src)})
    print(f"Created projects/{name} ({duration(src):.1f}s)")


def cmd_transcribe(a):
    p = proj(a.name)
    import numpy as np
    from faster_whisper import WhisperModel
    # Decode with ffmpeg: faster-whisper's own decoder breaks on recent PyAV versions.
    pcm = subprocess.run(["ffmpeg", "-v", "error", "-i", load(p / "project.json")["source"], "-vn", "-ac", "1",
                          "-ar", "16000", "-f", "s16le", "-"], capture_output=True, check=True).stdout
    audio = np.frombuffer(pcm, np.int16).astype(np.float32) / 32768
    if not len(audio):
        sys.exit("This video has no sound to transcribe.")
    model = WhisperModel(a.model, compute_type="int8")
    segs, info = model.transcribe(audio, language=a.lang, word_timestamps=True)
    words = [{"word": w.word.strip(), "start": round(w.start, 3), "end": round(w.end, 3)}
             for s in segs for w in s.words]
    save(p / "words.json", {"language": info.language, "words": words})
    print(f"{info.language}: {len(words)} words\n" + " ".join(w["word"] for w in words))


def cmd_roughcut(a):
    """Phrases = runs of words without a long pause. Every phrase stays in
    cuts.json, so anything dropped can be restored in the player."""
    p = proj(a.name)
    words, total = load(p / "words.json")["words"], load(p / "project.json")["duration"]
    if (p / "cuts.json").exists() and not a.force:
        sys.exit("cuts.json exists and may hold the user's own edits. Use --force to start over.")
    phrases, cur = [], []
    for w in words:
        filler = clean(w["word"]) in FILLERS
        if cur and (filler or w["start"] - cur[-1]["end"] > a.pause or
                    re.search(r"[.!?؟]$", cur[-1]["word"])):
            phrases.append(cur); cur = []
        if filler:
            phrases.append([w])
        else:
            cur.append(w)
    if cur:
        phrases.append(cur)
    segs = []
    for i, ph in enumerate(phrases):
        prev_end = phrases[i - 1][-1]["end"] if i else 0
        next_start = phrases[i + 1][0]["start"] if i + 1 < len(phrases) else total
        # Breathing room, but never into the neighbouring phrase.
        start = max(ph[0]["start"] - 0.10, (prev_end + ph[0]["start"]) / 2, 0)
        end = min(ph[-1]["end"] + 0.15, (next_start + ph[-1]["end"]) / 2, total)
        segs.append({"id": i, "start": round(start, 3), "end": round(end, 3), "keep": True, "reason": "",
                     "text": " ".join(w["word"] for w in ph)})
    toks = [[clean(w["word"]) for w in ph] for ph in phrases]
    for i, t in enumerate(toks):
        if len(t) == 1 and t[0] in FILLERS:
            segs[i].update(keep=False, reason="filler"); continue
        for j in range(i + 1, min(i + 5, len(toks))):
            n = 0
            while n < min(len(t), len(toks[j])) and t[n] == toks[j][n]:
                n += 1
            if n >= 3 or (n == len(t) and n >= 2):
                sure = n >= 0.6 * len(t)
                segs[i].update(keep=not sure, reason=f"repeated in {j}" if sure else f"CHECK: starts like {j}")
                break
    save(p / "cuts.json", {"segments": segs})
    kept = sum(s["end"] - s["start"] for s in segs if s["keep"])
    print(f"{total:.1f}s -> {kept:.1f}s, {len(segs)} phrases")
    for s in segs:
        if s["reason"]:
            print(f"  {'keep' if s['keep'] else 'DROP'} {s['id']} [{s['start']:.2f}] {s['text']}  ({s['reason']})")


def cmd_cut(a):
    p = proj(a.name)
    src, words = load(p / "project.json")["source"], load(p / "words.json")["words"]
    segs = [s for s in load(p / "cuts.json")["segments"] if s["keep"] and s["end"] - s["start"] > 0.05]
    if not segs:
        sys.exit("Every segment is cut; nothing to render.")
    parts, out_words, t = [], [], 0.0
    for i, s in enumerate(segs):
        n = max(1, round((s["end"] - s["start"]) * FPS))
        d, st = n / FPS, s["start"]
        # Whole frames on both sides, so sound and picture cannot drift apart over many cuts.
        parts.append(f"[0:v]trim=start={st}:duration={d + 0.2},setpts=PTS-STARTPTS,fps={FPS},tpad=stop_mode=clone:stop_duration=1,"
                     f"trim=end_frame={n},setpts=PTS-STARTPTS[v{i}];"
                     f"[0:a]atrim=start={st}:duration={d},asetpts=PTS-STARTPTS,aresample=48000,apad=whole_dur={d},"
                     f"afade=t=in:d=0.008,afade=t=out:st={max(0, d - 0.008)}:d=0.008[a{i}]")
        for w in words:
            mid = (w["start"] + w["end"]) / 2
            if st <= mid < s["end"]:
                out_words.append({"word": w["word"], "start": round(max(0, w["start"] - st) + t, 3),
                                  "end": round(min(d, w["end"] - st) + t, 3)})
        t += d
    graph = ";".join(parts) + ";" + "".join(f"[v{i}][a{i}]" for i in range(len(segs))) + f"concat=n={len(segs)}:v=1:a=1[v][a]"
    (p / "cut.filter").write_text(graph)
    run(["ffmpeg", "-v", "error", "-y", "-i", src, "-filter_complex_script", p / "cut.filter", "-map", "[v]", "-map", "[a]",
         "-c:v", "libx264", "-crf", "16", "-preset", "fast", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", p / "rough.mp4"])
    save(p / "rough_words.json", {"duration": round(t, 4), "words": out_words})
    print(f"rough.mp4: {t:.2f}s from {len(segs)} segments\n" + " ".join(w["word"] for w in out_words))


# ---------------------------------------------------------------- steps 3-4

def beats(p):
    """storyboard.json beats -> frame-exact ranges. A beat starts at its opening
    words, so it follows the speech when the cut changes."""
    rough, board = load(p / "rough_words.json"), load(p / "storyboard.json")
    toks, cursor, out = [clean(w["word"]) for w in rough["words"]], 0, []
    ids = [b["id"] for b in board["beats"]]
    if len(set(ids)) != len(ids) or not all(re.fullmatch(r"[a-z0-9-]+", i) for i in ids):
        sys.exit("Beat ids must be unique and use a-z, 0-9 and dashes.")
    for b in board["beats"]:
        want = [clean(x) for x in b["opens"].split()]
        at = next((i for i in range(cursor, len(toks)) if toks[i:i + len(want)] == want), None)
        if at is None:
            sys.exit(f"Beat '{b['id']}': the words \"{b['opens']}\" are not in the rough cut after the previous beat.")
        out.append({**b, "from": frame(rough["words"][at]["start"]) if out else 0.0})
        cursor = at + 1
    for b, nxt in zip(out, out[1:] + [None]):
        b["to"] = nxt["from"] if nxt else frame(rough["duration"])
        b["words"] = [{"word": w["word"], "start": round(w["start"] - b["from"], 3), "end": round(w["end"] - b["from"], 3)}
                      for w in rough["words"] if b["from"] - 0.02 <= w["start"] < b["to"] - 0.02]
        if b["to"] - b["from"] < 0.3:
            sys.exit(f"Beat '{b['id']}' is only {b['to'] - b['from']:.2f}s long.")
    return out


def captions(words, dur):
    groups, cur = [], []
    for w in words:
        if cur and (len(cur) == 3 or w["start"] - cur[-1]["end"] > 0.4 or re.search(r"[.,!?،؟:]$", cur[-1]["word"])):
            groups.append(cur); cur = []
        cur.append(w)
    if cur:
        groups.append(cur)
    out = []
    for i, g in enumerate(groups):
        end = min(groups[i + 1][0]["start"] if i + 1 < len(groups) else dur, g[-1]["end"] + 0.6, dur)
        text = " ".join(w["word"] for w in g).rstrip(".,،")
        st = max(0, g[0]["start"])
        if end - st > 0.03:
            out.append(f'<div class="cap clip" id="cap{i}" dir="auto" data-start="{st:.3f}" data-duration="{end - st:.3f}">'
                       f"<span>{html.escape(text)}</span></div>")
    return "\n".join(out)


def beat_dir(p, b, style):
    """Writes one self-contained HyperFrames project per beat; returns (dir, hash)."""
    frag = p / "beats" / f"{b['id']}.html"
    if not frag.exists():
        sys.exit(f"Missing {frag.relative_to(ROOT)}")
    layout, dur = b.get("layout", "split"), round(b["to"] - b["from"], 4)
    if layout not in ("split", "full", "speaker"):
        sys.exit(f"Beat '{b['id']}': layout must be split, full or speaker.")
    st = ROOT / "styles" / style
    if not (st / "style.css").exists():
        sys.exit(f"No style at styles/{style}/style.css")
    speaker = "" if layout == "full" else (f'<video id="speaker" class="clip" src="speaker.mp4" muted playsinline '
                                           f'data-start="0" data-duration="{dur}"></video>')
    page = f"""<!doctype html>
<html><head><meta charset="utf-8"><meta name="viewport" content="width=1080, height=1920">
<script src="gsap.min.js"></script><link rel="stylesheet" href="style.css"></head>
<body><div id="root" class="{layout}" data-composition-id="main" data-start="0" data-duration="{dur}" data-width="1080" data-height="1920">
{speaker}
<script>
const DUR = {dur}, WORDS = {json.dumps(b['words'], ensure_ascii=False).replace('</', '<\\/')};
const norm = s => s.toLowerCase().replace(/[^\\p{{L}}\\p{{N}}']/gu, "").replace(/\\u0640/g, "");
// Second at which a word is spoken inside this beat; throws on a typo.
const at = (w, n = 1) => {{ const m = WORDS.filter(x => norm(x.word) === norm(w))[n - 1]; if (!m) throw new Error("Word not in this beat: " + w); return Math.max(0, m.start); }};
const tl = gsap.timeline({{ paused: true }});
</script>
<div id="panel">
{frag.read_text('utf8')}
</div>
{captions(b['words'], dur)}
</div>
<script>
window.__timelines = window.__timelines || {{}};
window.__timelines["main"] = tl;
</script></body></html>"""
    files = [f for f in sorted(st.iterdir()) if f.is_file()]
    assets = sorted((p / "assets").iterdir()) if (p / "assets").is_dir() else []
    used = [f for f in assets if f.name in page]
    rough = hashlib.sha256((p / "rough.mp4").read_bytes()).hexdigest()
    h = hashlib.sha256((page + ("" if layout == "full" else f"{rough}{b['from']}")).encode())
    for f in files + used:
        h.update(f.name.encode() + f.read_bytes())
    d = p / "build" / b["id"]
    shutil.rmtree(d, ignore_errors=True)
    d.mkdir(parents=True)
    (d / "index.html").write_text(page, "utf8")
    for f in files:
        shutil.copy(f, d)
    if used:
        (d / "assets").mkdir()
        for f in used:
            shutil.copy(f, d / "assets")
    shutil.copy(ROOT / "node_modules/gsap/dist/gsap.min.js", d)
    if speaker:
        run(["ffmpeg", "-v", "error", "-y", "-ss", f"{b['from']:.4f}", "-i", p / "rough.mp4", "-frames:v", round(dur * FPS), "-an",
             "-c:v", "libx264", "-crf", "16", "-preset", "fast", "-pix_fmt", "yuv420p", "-g", "15", d / "speaker.mp4"])
    return d, h.hexdigest()[:16]


def hyper(*args):
    import os
    exe = ROOT / "node_modules/.bin/hyperframes"
    if not exe.exists():
        sys.exit("Run npm install in claude-edit first.")
    return run([exe, *args], env={**os.environ, "HYPERFRAMES_NO_TELEMETRY": "1"}, cwd=ROOT)


def cmd_board(a):
    p = proj(a.name)
    rows = []
    (p / "stills").mkdir(exist_ok=True)
    for b in beats(p):
        mid, still = b["from"] + (b["to"] - b["from"]) * 0.7, p / "stills" / f"{b['id']}.jpg"
        if (p / "beats" / f"{b['id']}.html").exists():
            d, _ = beat_dir(p, b, a.style)
            hyper("snapshot", d, "--at", f"{mid - b['from']:.2f}", "--no-end", "-o", d / "snap")
            src = sorted((d / "snap").glob("*.png"))[0]
            run(["ffmpeg", "-v", "error", "-y", "-i", src, "-vf", "scale=360:-2", "-frames:v", "1", "-update", "1", still])
        else:
            run(["ffmpeg", "-v", "error", "-y", "-ss", f"{mid:.2f}", "-i", p / "rough.mp4", "-frames:v", "1", "-update", "1", "-vf", "scale=360:-2", still])
        e = lambda k: html.escape(str(b.get(k, "")))
        rows.append(f"<tr><td>{e('id')}<br><small>{b['from']:.1f}-{b['to']:.1f}s</small></td><td dir=auto>{html.escape(' '.join(w['word'] for w in b['words']))}</td>"
                    f"<td><img src='stills/{still.name}'></td><td dir=auto>{e('visual')}</td><td dir=auto>{e('motion')}</td><td>{e('missing')}</td></tr>")
        print(f"{b['id']:14} {b['from']:6.2f}-{b['to']:6.2f}  {b.get('visual', '')}")
    (p / "board.html").write_text("<meta charset=utf-8><title>Storyboard</title><style>body{font:16px system-ui;margin:24px}td,th{padding:12px;border-bottom:1px solid #ccc;vertical-align:top;text-align:start}img{width:180px;border-radius:8px}</style>"
                                  "<table><tr><th>Beat<th>Line<th>Still<th>Visual<th>What moves<th>Missing footage</tr>" + "".join(rows) + "</table>", "utf8")
    print(f"Open projects/{a.name}/board.html")


def cmd_build(a):
    p, clips = proj(a.name), []
    cache, out = p / "cache", p / "out"
    cache.mkdir(exist_ok=True); out.mkdir(exist_ok=True)
    for b in beats(p):
        d, h = beat_dir(p, b, a.style)
        clip = cache / f"{b['id']}-{h}.mp4"
        if clip.exists():
            print(f"cached   {b['id']}")
        else:
            print(f"render   {b['id']} ({b['to'] - b['from']:.1f}s)", flush=True)
            tmp = d / "out.mp4"
            hyper("render", d, "-o", tmp, "-f", FPS, "--quiet", "--no-best-effort")
            want = round((b["to"] - b["from"]) * FPS)
            got = int(run(["ffprobe", "-v", "error", "-count_frames", "-select_streams", "v", "-show_entries", "stream=nb_read_frames", "-of", "csv=p=0", tmp]).strip().strip(","))
            if abs(got - want) > 1:
                sys.exit(f"Beat {b['id']} rendered {got} frames, expected {want}.")
            # Same codec settings and exact length for every clip, so joining cannot shift the sound.
            run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-an", "-vf", f"tpad=stop_mode=clone:stop=2,fps={FPS}", "-frames:v", want,
                 "-c:v", "libx264", "-crf", "17", "-preset", "medium", "-pix_fmt", "yuv420p", "-video_track_timescale", "15360", d / "clip.mp4"])
            for old in cache.glob(f"{b['id']}-????????????????.mp4"):
                old.unlink()
            shutil.move(d / "clip.mp4", clip)
        clips.append(clip)
    (p / "join.txt").write_text("".join(f"file '{str(c).replace(chr(39), chr(39) + chr(92) + chr(39) * 2)}'\n" for c in clips))
    run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", p / "join.txt", "-i", p / "rough.mp4", "-map", "0:v", "-map", "1:a",
         "-c:v", "copy", "-af", "loudnorm=I=-14:TP=-1.5", "-ar", "48000", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out / "final.mp4"])
    v, r = duration(out / "final.mp4"), load(p / "rough_words.json")["duration"]
    print(f"projects/{a.name}/out/final.mp4  {v:.2f}s" + ("" if abs(v - r) < 0.12 else f"  WARNING: rough cut is {r:.2f}s"))


def cmd_sheet(a):
    p = proj(a.name)
    for old in (p / "out").glob("sheet-*.jpg"):
        old.unlink()
    # One frame per second, 6 per row: cell N (from 0) is second N.
    run(["ffmpeg", "-v", "error", "-y", "-i", p / "out/final.mp4", "-vf", "fps=1,scale=270:-2,tile=6x3:padding=4", p / "out/sheet-%02d.jpg"])
    print("\n".join(str(f) for f in sorted((p / "out").glob("sheet-*.jpg"))))


def cmd_ref(a):
    exe = shutil.which("yt-dlp") or sys.exit("yt-dlp is not installed (brew install yt-dlp)")
    subprocess.run([exe, "-f", "bv*[height<=1920]+ba/b", "--merge-output-format", "mp4", "-o",
                    str(ROOT / "references" / "%(title).60B-%(id)s.%(ext)s"), "--", a.url], check=True)


def cmd_player(a):
    sys.path.insert(0, str(ROOT / "tools"))
    import player
    player.serve(proj(a.name), a.port)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("new"); c.add_argument("video"); c.add_argument("--name")
    c = sub.add_parser("ref"); c.add_argument("url")
    for n in ("transcribe", "roughcut", "player", "cut", "board", "build", "sheet"):
        c = sub.add_parser(n); c.add_argument("name")
        if n == "transcribe":
            c.add_argument("--model", default="small"); c.add_argument("--lang")
        if n == "roughcut":
            c.add_argument("--pause", type=float, default=0.45); c.add_argument("--force", action="store_true")
        if n == "player":
            c.add_argument("--port", type=int, default=4700)
        if n in ("board", "build"):
            c.add_argument("--style", default="default")
    a = ap.parse_args()
    globals()[f"cmd_{a.cmd}"](a)


if __name__ == "__main__":
    main()
