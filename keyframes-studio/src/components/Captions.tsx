import React, { useMemo } from "react";
import { interpolate, spring, useCurrentFrame, useVideoConfig } from "remotion";
import { endsPhrase, forDisplay, isArabic, normalizeWord } from "../lib/text";
import { INK, YELLOW, theme } from "../lib/theme";
import { toFrame, type VoiceTrack, type Word } from "../lib/words";

type Phrase = { words: (Word & { i: number })[]; start: number; end: number };

// Splits the voice into short on-screen phrases: max `maxWords` words, broken
// early on punctuation or a pause, so captions never turn into paragraphs.
function toPhrases(words: Word[], maxWords: number): Phrase[] {
  const phrases: Phrase[] = [];
  let cur: Phrase["words"] = [];
  words.forEach((w, i) => {
    cur.push({ ...w, i });
    const next = words[i + 1];
    const pause = next ? next.start - w.end > 0.28 : true;
    const punct = endsPhrase(w.word);
    if (cur.length >= maxWords || pause || punct) {
      phrases.push({ words: cur, start: cur[0].start, end: w.end });
      cur = [];
    }
  });
  return phrases;
}

// A round ink outline made of shadows: a text stroke grows spikes on Arabic letters.
const OUTLINE = [11, 6]
  .flatMap((r) => Array.from({ length: 24 }, (_, i) => `${(r * Math.cos((i * Math.PI) / 12)).toFixed(1)}px ${(r * Math.sin((i * Math.PI) / 12)).toFixed(1)}px 0 ${INK}`))
  .join(", ");

// Words to box-highlight (product names, numbers, the key noun of a line).
const isKeyword = (w: string, keywords: Set<string>) =>
  /\p{N}/u.test(w) || keywords.has(normalizeWord(w));

export const Captions: React.FC<{
  track: VoiceTrack;
  keywords?: string[];
  maxWords?: number;
  top?: number;
  comic?: boolean; // white with a thick black outline, key words yellow
  clean?: "dark" | "light" | "mint"; // plain letters: dark ones for a light scene, light ones for a dark scene
}> = ({ track, keywords = [], maxWords = 3, top = 260, comic = false, clean }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const phrases = useMemo(() => toPhrases(track.words, maxWords), [track, maxWords]);
  const keys = useMemo(() => new Set(keywords.map(normalizeWord)), [keywords]);
  // Decided once per video so a lone English word never flips the layout.
  const arabic = useMemo(() => isArabic(track.text), [track]);
  const t = frame / fps;

  // Hold the previous phrase through short gaps so the caption never blinks out.
  const phrase =
    [...phrases].reverse().find((p) => t >= p.start - 0.02) ?? null;
  if (!phrase || t > phrase.end + 0.6) return null;

  return (
    <div
      dir={arabic ? "rtl" : "ltr"}
      style={{
        position: "absolute",
        top,
        left: comic ? 40 : 80,
        right: comic ? 40 : 80,
        textAlign: "center",
        fontFamily: theme.font,
        fontSize: arabic ? 84 : 92,
        lineHeight: arabic ? 1.4 : 1.15,
        // Any letter spacing breaks the joins between Arabic letters.
        letterSpacing: arabic ? 0 : -1.5,
      }}
    >
      {phrase.words.map((w) => {
        const startF = toFrame(w.start);
        const spoken = frame >= startF;
        const current =
          spoken && (phrase.words.find((x) => x.i === w.i + 1)?.start ?? Infinity) > t;
        const pop = spring({ frame: frame - startF, fps, config: { damping: 14, mass: 0.5 } });
        const key = isKeyword(w.word, keys);
        if (comic) {
          // Only spoken words show, each popping in; the rest keep their place.
          return (
            <span
              key={w.i}
              style={{
                display: "inline-block",
                margin: "0 11px",
                fontWeight: 800,
                fontSize: 92,
                lineHeight: 1.35,
                color: key ? YELLOW : "#fff",
                textShadow: OUTLINE,
                opacity: spoken ? 1 : 0,
                transform: `scale(${interpolate(pop, [0, 1], [0.7, 1])}) rotate(${key ? -2 : 0}deg)`,
              }}
            >
              {forDisplay(w.word)}
            </span>
          );
        }
        if (clean) {
          return (
            <span
              key={w.i}
              style={{
                display: "inline-block",
                margin: "0 11px",
                fontWeight: 800,
                fontSize: 88,
                lineHeight: 1.35,
                whiteSpace: "nowrap",
                color: key ? { dark: "#0071e3", light: "#2997ff", mint: "#7dffb8" }[clean] : clean === "dark" ? "#1d1d1f" : "#f5f5f7",
                opacity: spoken ? Math.min(1, pop * 1.5) : 0,
                transform: `translateY(${(1 - pop) * 26}px)`,
              }}
            >
              {forDisplay(w.word)}
            </span>
          );
        }
        return (
          <span
            key={w.i}
            style={{
              display: "inline-block",
              margin: "0 14px",
              // Arabic words change width a lot with weight, which would re-wrap the
              // line mid-phrase, so weight and padding stay constant.
              fontWeight: arabic || current || key ? 800 : 600,
              color: spoken ? theme.text : theme.textDim,
              opacity: spoken ? 1 : 0.55,
              transform: `scale(${spoken ? interpolate(pop, [0, 1], [0.86, 1]) : 0.96})`,
              padding: key && (spoken || arabic) ? "0 12px" : 0,
              outline: key && spoken ? `3px solid ${theme.highlight}` : "none",
              background: key && spoken ? "rgba(91,140,255,0.16)" : "transparent",
            }}
          >
            {forDisplay(w.word)}
          </span>
        );
      })}
    </div>
  );
};
