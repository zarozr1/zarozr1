"""Words -> voice.json. Real times from a words file if given, else an estimate.
  python3 src/videos/ipad-mini/track.py [words.json seconds]
Product names are shown the way Apple writes them."""
import json, re, sys

D = "src/videos/ipad-mini/"
NAMES = [("آيفون إير", "iPhone Air"), ("آيباد ميني", "iPad mini"), ("أبل", "Apple"), ("أوليد", "OLED"), ("لليش تِك", "لليش تك")]
bare = lambda w: re.sub(r"[.،:؟!]", "", w)
text = open(D + "script.txt", encoding="utf8").read().split()
if len(sys.argv) > 1:
    words, duration = json.load(open(sys.argv[1])), float(sys.argv[2])
    assert [w["word"] for w in words] == text
else:
    t, words = 0.12, []
    for w in text:
        n = 0.13 + 0.055 * len(re.sub(r"[^\u0621-\u064a]", "", w))
        words.append(dict(word=w, start=round(t, 3), end=round(t + n, 3)))
        t += n + 0.03 + (0.42 if w.endswith("...") else 0.36 if w[-1] in ".!؟" else 0.2 if w[-1] in "،:" else 0)
    duration = t
out, i = [], 0
while i < len(words):
    w, n = dict(words[i]), 1
    for said, shown in NAMES:
        k = len(said.split())
        if [bare(x["word"]) for x in words[i : i + k]] == said.split():
            n = k
            w = dict(word=shown + re.search(r"[.،:؟!]*$", words[i + k - 1]["word"]).group(), start=w["start"], end=words[i + k - 1]["end"])
    out.append(w)
    i += n
json.dump(dict(text=" ".join(w["word"] for w in out), audio="voice.mp3" if len(sys.argv) > 1 else None, duration=round(duration, 2), words=out),
          open(D + "voice.json", "w", encoding="utf8"), ensure_ascii=False, indent=1)
print(round(duration, 1), "s:", " ".join(w["word"] for w in out))
