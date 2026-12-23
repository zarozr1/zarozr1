// Paper-collage kit: one prop per scene, words written on the spoken beat,
// and fast blurred whips between scenes. Rules: keyframes/05-paper-style.md
import React, { useId } from "react";
import {
  AbsoluteFill,
  Audio,
  Easing,
  Img,
  interpolate,
  Sequence,
  spring,
  staticFile,
  useCurrentFrame,
  useVideoConfig,
} from "remotion";
import { paper } from "../lib/theme";
import { clean, toFrame, type VoiceTrack } from "../lib/words";

const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const ENTER = 20;
const EXIT = 9;

export const PaperBackground: React.FC = () => (
  <AbsoluteFill
    style={{ background: `radial-gradient(circle at 50% 42%, ${paper.bg} 45%, ${paper.bgEdge} 115%)` }}
  >
    <svg width="100%" height="100%" style={{ opacity: 0.16, mixBlendMode: "multiply" }}>
      <filter id="paper-grain">
        <feTurbulence type="fractalNoise" baseFrequency="0.75" numOctaves={3} seed={4} />
        <feColorMatrix type="saturate" values="0" />
      </filter>
      <rect width="100%" height="100%" filter="url(#paper-grain)" />
    </svg>
  </AbsoluteFill>
);

export type Whip = "up" | "side" | "blinds" | "flood" | "none";

// Scene wrapper. Enters with a directional motion blur and leaves the same way,
// so two neighbouring scenes read as one camera whip.
export const PaperScene: React.FC<{
  children: React.ReactNode;
  enter?: Whip;
  exit?: "up" | "side" | "none";
}> = ({ children, enter = "up", exit = "up" }) => {
  const frame = useCurrentFrame();
  const { durationInFrames: dur, width, height } = useVideoConfig();
  const id = useId().replace(/[^a-zA-Z0-9]/g, "");
  const inP = interpolate(frame, [0, ENTER], [1, 0], { ...clamp, easing: Easing.out(Easing.exp) });
  const outP =
    exit === "none"
      ? 0
      : interpolate(frame, [dur - EXIT, dur], [0, 1], { ...clamp, easing: Easing.in(Easing.cubic) });
  const enterSide = enter === "side" || enter === "blinds";
  const moveIn = enter === "none" || enter === "flood" ? 0 : inP;
  const x = (enterSide ? moveIn * width * 0.6 : 0) - (exit === "side" ? outP * width * 0.6 : 0);
  const y = (enter === "up" ? moveIn * height * 0.5 : 0) - (exit === "up" ? outP * height * 0.5 : 0);
  const blurX = (enterSide ? moveIn : 0) * 60 + (exit === "side" ? outP * 45 : 0);
  const blurY = (enter === "up" ? moveIn : 0) * 60 + (exit === "up" ? outP * 45 : 0);
  const blurred = blurX + blurY > 0.4;
  const push = interpolate(frame, [0, dur], [1, 1.045]);
  return (
    <AbsoluteFill>
      {blurred ? (
        <svg width={0} height={0} style={{ position: "absolute" }}>
          <filter id={id} x="-20%" y="-20%" width="140%" height="140%">
            <feGaussianBlur stdDeviation={`${blurX} ${blurY}`} />
          </filter>
        </svg>
      ) : null}
      <AbsoluteFill
        style={{
          transform: `translate(${x}px, ${y}px) scale(${push})`,
          filter: blurred ? `url(#${id})` : undefined,
        }}
      >
        {children}
      </AbsoluteFill>
      {enter === "blinds" ? <Blinds /> : null}
      {enter === "flood" ? <Flood /> : null}
    </AbsoluteFill>
  );
};

// Slanted dark strips that sweep off to the left, one after the other.
const Blinds: React.FC = () => {
  const frame = useCurrentFrame();
  const shades = [paper.ink, paper.accentDark, "#33691f", "#7d8f4a", paper.bgEdge];
  return (
    <AbsoluteFill style={{ overflow: "hidden" }}>
      {shades.map((c, i) => {
        const p = interpolate(frame, [i * 1.5, 11 + i * 1.5], [0, 1], { ...clamp, easing: Easing.inOut(Easing.quad) });
        return p >= 1 ? null : (
          <div
            key={i}
            style={{
              position: "absolute",
              top: -100,
              bottom: -100,
              left: `${i * 20 - 6}%`,
              width: "28%",
              background: c,
              filter: "blur(5px)",
              transform: `translateX(${-p * 1500}px) skewX(-6deg)`,
            }}
          />
        );
      })}
    </AbsoluteFill>
  );
};

// Full accent-colour card that lifts away: use once per video, on the turn.
const Flood: React.FC = () => {
  const frame = useCurrentFrame();
  const p = interpolate(frame, [4, 20], [0, 1], { ...clamp, easing: Easing.inOut(Easing.cubic) });
  return p >= 1 ? null : (
    <AbsoluteFill style={{ background: paper.accent, transform: `translateY(${-p * 105}%)` }} />
  );
};

// Writes the scene's spoken words. Plain words fade in small; the consecutive
// `hero` words are drawn huge in the accent colour. Words are never split into
// letters, which would break Arabic joining.
export const PaperLine: React.FC<{
  track: VoiceTrack;
  sceneStart: number;
  hero: string; // one or more consecutive words, as spoken
  heroText?: string; // drawn instead of the spoken words, e.g. "45%"
  top?: number;
  heroSize?: number;
  heroDrop?: number; // extra gap; Aref Ruqaa stacks words like "الشمس" into the line above
}> = ({ track, sceneStart, hero, heroText, top = 260, heroSize = 210, heroDrop = 0 }) => {
  const frame = useCurrentFrame();
  const { durationInFrames, fps } = useVideoConfig();
  const words = track.words
    .map((w) => ({ text: w.word, at: toFrame(w.start) - sceneStart }))
    .filter((w) => w.at >= (sceneStart === 0 ? -1 : 0) && w.at < durationInFrames);
  const target = hero.split(/\s+/).map(clean);
  const h = words.findIndex((_, i) => target.every((t, k) => words[i + k] && clean(words[i + k].text) === t));
  if (h < 0) throw new Error(`Hero "${hero}" is not spoken in the scene starting at frame ${sceneStart}`);
  const rtl = /[\u0590-\u08ff]/.test(hero);

  const small = (list: typeof words) => (
    <div style={{ fontFamily: paper.lead, fontSize: 62, lineHeight: 1.5, color: paper.ink, minHeight: 93 }}>
      {list.map((w, i) => (
        <span key={i} style={{ opacity: interpolate(frame - w.at, [-2, 6], [0, 1], clamp) }}>
          {w.text}{" "}
        </span>
      ))}
    </div>
  );
  return (
    <div dir={rtl ? "rtl" : "ltr"} style={{ position: "absolute", top, left: 40, right: 40, textAlign: "center" }}>
      {small(words.slice(0, h))}
      <div
        style={{
          fontFamily: paper.hero,
          fontStyle: rtl ? "normal" : "italic",
          fontWeight: 700,
          fontSize: heroSize,
          marginTop: heroDrop,
          lineHeight: rtl ? 1.35 : 1.1,
          color: paper.accent,
          whiteSpace: "nowrap",
        }}
      >
        {(heroText ? [{ ...words[h], text: heroText }] : words.slice(h, h + target.length)).map((w, i) => {
          const f = frame - w.at;
          const wipe = interpolate(f, [-2, 14], [0, 130], { ...clamp, easing: Easing.out(Easing.quad) });
          const s = spring({ frame: f + 2, fps, config: { damping: 13, mass: 0.6 } });
          const mask = `linear-gradient(to ${rtl ? "left" : "right"}, #000 ${wipe - 30}%, transparent ${wipe}%)`;
          return (
            <span
              key={i}
              style={{
                display: "inline-block",
                // Room for Arabic tails and italic overhang; the mask clips at this box.
                padding: "50px 24px",
                margin: "-50px -8px",
                transform: `translateY(${(1 - s) * 50}px) rotate(${(1 - s) * -5}deg)`,
                WebkitMaskImage: mask,
                maskImage: mask,
              }}
            >
              {w.text.replace(/[.,،؛;:]$/, "")}
            </span>
          );
        })}
      </div>
      {small(words.slice(h + target.length))}
    </div>
  );
};

// A prop that slaps onto the page and settles with a wobble. Pass `src` (a
// transparent PNG in public/, see scripts/cutout.sh) or draw children.
export const Cutout: React.FC<{
  at?: number;
  x: number; // centre
  y: number;
  width: number;
  rotate?: number;
  from?: "bottom" | "top" | "left" | "right" | "scale";
  src?: string;
  mono?: boolean; // force photos to warm black and white
  sway?: number; // idle rocking, degrees
  children?: React.ReactNode;
}> = ({ at = 0, x, y, width, rotate = 0, from = "bottom", src, mono = true, sway = 1.6, children }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const f = frame - at;
  if (f < 0) return null;
  const s = spring({ frame: f, fps, config: { damping: 11, mass: 0.7, stiffness: 120 } });
  const off = (1 - s) * 700;
  const dx = from === "left" ? -off : from === "right" ? off : 0;
  const dy = from === "bottom" ? off : from === "top" ? -off : 0;
  const rot = rotate + (1 - s) * 14 + Math.sin(f / 26) * sway;
  return (
    <div
      style={{
        position: "absolute",
        left: x,
        top: y,
        width,
        transform: `translate(-50%, -50%) translate(${dx}px, ${dy}px) rotate(${rot}deg) scale(${from === "scale" ? s : 1})`,
        filter: "drop-shadow(0 14px 14px rgba(55,53,42,0.35))",
      }}
    >
      {src ? (
        <Img
          src={staticFile(src)}
          style={{ width: "100%", display: "block", filter: mono ? "grayscale(1) contrast(1.25) sepia(0.28)" : undefined }}
        />
      ) : (
        children
      )}
    </div>
  );
};

// Accent circle behind a prop.
export const Disc: React.FC<{ at?: number; x: number; y: number; r: number }> = ({ at = 0, x, y, r }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const s = spring({ frame: frame - at, fps, config: { damping: 14 } });
  return (
    <div
      style={{
        position: "absolute", left: x - r, top: y - r, width: r * 2, height: r * 2,
        borderRadius: "50%", background: paper.accent, transform: `scale(${s})`,
      }}
    />
  );
};

export const Sparkles: React.FC<{ at: number; points: [number, number, number][] }> = ({ at, points }) => {
  const frame = useCurrentFrame();
  return (
    <svg width="100%" height="100%" style={{ position: "absolute" }}>
      {points.map(([x, y, r], i) => {
        const f = frame - at - i * 5;
        const k = interpolate(f, [0, 8], [0, 1], clamp) * (0.8 + 0.2 * Math.sin(f / 7));
        return (
          <path
            key={i}
            transform={`translate(${x} ${y}) scale(${k * r}) rotate(${f * 0.4})`}
            d="M0 -1 Q0.12 -0.12 1 0 Q0.12 0.12 0 1 Q-0.12 0.12 -1 0 Q-0.12 -0.12 0 -1Z"
            fill={paper.ink}
          />
        );
      })}
    </svg>
  );
};

// One-shot sound on a beat. Files are synthesized by scripts/make-sfx.sh.
export const Sfx: React.FC<{ name: "whoosh" | "pop" | "tick" | "hit" | "snip"; at?: number; volume?: number }> = ({
  name, at = 0, volume = 0.5,
}) => (
  <Sequence from={Math.max(0, at)} name={`sfx ${name}`} layout="none">
    <Audio src={staticFile(`sfx/${name}.wav`)} volume={volume} />
  </Sequence>
);
