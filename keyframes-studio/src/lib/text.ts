// Arabic and English text handling shared by captions, anchors and labels.

export const isArabic = (s: string) => /\p{Script=Arabic}/u.test(s);

// Short vowels (tashkeel) and the stretching line (tatweel).
const MARKS = /[\u0610-\u061A\u064B-\u065F\u0670\u06D6-\u06ED\u0640]/g;

// Scripts may carry tashkeel to steer the voice; captions show the word without it,
// except tanween on alef ("أصلاً"), which everyday spelling keeps.
export const forDisplay = (s: string) =>
  s.replace(MARKS, (m, i: number) => (m === "\u064B" && (s[i - 1] === "ا" || s[i + 1] === "ا") ? m : ""));

// Comparable form of a word: no case, punctuation or tashkeel, and the spellings
// people mix up in Arabic (أ إ آ ا / ى ي / ة ه) count as the same letter.
export const normalizeWord = (s: string) =>
  s
    .replace(MARKS, "")
    .toLowerCase()
    .replace(/[أإآٱ]/g, "ا")
    .replace(/ى/g, "ي")
    .replace(/ة/g, "ه")
    .replace(/[^\p{L}\p{N}']/gu, "");

// Ends a caption phrase: Latin or Arabic punctuation.
export const endsPhrase = (s: string) => /[.,!?;:،؛؟…]$/.test(s);
