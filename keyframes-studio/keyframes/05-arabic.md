# Rule 5: Arabic videos

## Script

- One dialect from start to end, the one in `brand.md`. Write it the way it is
  spoken; do not translate an English script word for word.
- Hook under 15 words. Never open with "أهلاً بيكم", "في الفيديو ده", "هل تعلم"
  or "السلام عليكم يا جماعة".
- Aim for 120–145 spoken words per minute.
- Write numbers as words ("ستين في المية") so the voice reads them correctly.
- Add tashkeel only to a word the voice gets wrong. Captions hide it.
- Use Arabic punctuation (، ؟ ؛). It controls pauses and caption breaks.

## Sync

- `anchor`, `beat()` and `keywords` match whole spoken words, prefixes included:
  if the voice says "والقلم", write `"والقلم"`, not `"القلم"`. Tashkeel, hamza
  forms and ة/ه do not matter.

## Design

- **Never set `letterSpacing` on Arabic text.** It breaks the letters apart. Use
  `<Label>` for labels; it handles this.
- Add `dir="rtl"` to any element with Arabic you write yourself.
- Do not animate Arabic letter by letter; animate whole words.
- Sequences read right to left: step 1 is on the right, arrows point left.
- Keep Latin brand names and digits as they are; do not mix ١٢٣ and 123.

## Review

- [ ] Letters are joined, and words read right to left on every sheet
- [ ] Question marks and commas sit at the left end of the phrase
- [ ] The voice's dialect matches the script

- Text inside a filled box needs extra room at the bottom (about 0.24em): the dots of a final ي fall below the line and vanish on the dark background. `Badge` does this.

## Voice (user's note: the first voice sounded like AI)

- Use `eleven_v4` with a Levantine voice, never `eleven_multilingual_v2`. Never speed the audio up; cut words instead.
- Write it as talk, not as text: "طيب ليش؟ شوف..." between facts, and pauses with "...".
- One tag per change of mood (`[curious]`, `[chuckles]`, `[warmly]`), not on every line. Remove the tags from `words.json`.
- Have the user hear a 15 second sample before a full read.
