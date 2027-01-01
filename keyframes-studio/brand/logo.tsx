import React from "react";
import { AbsoluteFill, Audio, Composition, Easing, interpolate, random, registerRoot, spring, staticFile, useCurrentFrame } from "remotion";
import { loadFont } from "@remotion/fonts";

// Apple's own typefaces may not be used for a logo, so these are the closest open ones.
loadFont({ family: "Logo Latin", url: staticFile("fonts/inter-display-latin-600-normal.woff2"), weight: "600", format: "woff2" });
loadFont({ family: "Logo Arabic", url: staticFile("fonts/ibm-plex-sans-arabic-arabic-600-normal.woff2"), weight: "600", format: "woff2" });

// The page's logo coming alive: a light draws the ring, the name lands inside it, a glint crosses it.
const BLUE = "#2f8dff", VIOLET = "#7a5cff", PINK = "#ff3d8b";
const C = 540, Y = 900, R = 476, CLOSE = 46, NAME = 50, TECH = 68;
const ramp = (f: number, a: number, b: number, from = 0, to = 1) => interpolate(f, [a, b], [from, to], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: Easing.inOut(Easing.cubic) });
const pop = (f: number, at: number) => spring({ frame: f - at, fps: 60, config: { damping: 13, stiffness: 130 } });
const word: React.CSSProperties = { position: "absolute", left: 0, right: 0, textAlign: "center", fontFamily: "Logo Latin, Logo Arabic", fontWeight: 600, lineHeight: 1, whiteSpace: "nowrap" };

const Logo: React.FC = () => {
  const f = useCurrentFrame();
  const draw = ramp(f, -8, CLOSE);
  const angle = -Math.PI / 2 + draw * Math.PI * 2;
  const beat = f < CLOSE ? 0 : Math.exp(-(f - CLOSE) / 16);
  const breath = 0.5 + 0.5 * Math.sin(f / 22);
  const tech = pop(f, TECH);
  const glint = ramp(f, 112, 160, -900, 900);
  const on = ramp(f, NAME - 4, NAME + 30);
  const glow = (x: number, y: number, c: string, o: number) => <div style={{ position: "absolute", left: x - 380, top: y - 380, width: 760, height: 760, borderRadius: "50%", background: `radial-gradient(circle, ${c}, transparent 68%)`, opacity: o * (0.25 * draw + 0.75 * on) + 0.35 * beat }} />;
  return (
    <AbsoluteFill style={{ background: "#000", overflow: "hidden" }}>
      <Audio src={staticFile("brand/logo.wav")} />
      <AbsoluteFill style={{ transform: `scale(${1 + 0.035 * beat + ramp(f, 0, 240, 0, 0.02)})`, transformOrigin: `${C}px ${Y}px` }}>
        {glow(C - 150 + 30 * Math.sin(f / 40), Y - 80, BLUE, 0.42)}
        {glow(C + 170 - 30 * Math.sin(f / 40), Y + 110, PINK, 0.34)}
        {glow(C, Y, VIOLET, 0.34 + 0.14 * breath)}
        <svg width={1080} height={1920} style={{ position: "absolute", overflow: "visible" }}>
          <defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stopColor={BLUE} /><stop offset=".5" stopColor={VIOLET} /><stop offset="1" stopColor={PINK} /></linearGradient></defs>
          {[34, 0].map((blur) => (
            <g key={blur} style={{ filter: blur ? `blur(${blur}px)` : undefined, opacity: blur ? 0.7 + 0.3 * breath : 1 }}>
              <path d={`M${C} ${Y - R}A${R} ${R} 0 1 1 ${C - 0.01} ${Y - R}`} fill="none" stroke="url(#g)" strokeWidth={blur ? 20 : 13} strokeLinecap="round" pathLength={1} strokeDasharray={draw >= 1 ? undefined : `${draw} 2`} />
            </g>
          ))}
        </svg>
        {f < CLOSE + 6 ? <div style={{ position: "absolute", left: C + R * Math.cos(angle) - 90, top: Y + R * Math.sin(angle) - 90, width: 180, height: 180, borderRadius: "50%", background: "radial-gradient(circle, #fff 8%, rgba(150,180,255,.6) 26%, transparent 66%)", opacity: 1 - ramp(f, CLOSE, CLOSE + 6) }} /> : null}
        {[0, 9].map((d) => {
          const p = ramp(f, CLOSE + d, CLOSE + d + 44);
          return p > 0 && p < 1 ? <div key={d} style={{ position: "absolute", left: C - R - 240 * p, top: Y - R - 240 * p, width: 2 * (R + 240 * p), height: 2 * (R + 240 * p), borderRadius: "50%", border: `${7 * (1 - p)}px solid ${d ? PINK : "#9cc8ff"}`, opacity: 1 - p }} /> : null;
        })}
        {Array.from({ length: 36 }, (_, i) => {
          const a = random(`a${i}`) * Math.PI * 2, p = ramp(f, CLOSE, CLOSE + 50 + random(`t${i}`) * 50), d = R + 30 + 330 * p * random(`d${i}`), s = 5 + 9 * random(`s${i}`);
          return p > 0 && p < 1 ? <div key={i} style={{ position: "absolute", left: C + Math.cos(a) * d, top: Y + Math.sin(a) * d, width: s, height: s, borderRadius: "50%", background: [BLUE, VIOLET, PINK, "#fff"][i % 4], opacity: 1 - p }} /> : null;
        })}
        <AbsoluteFill style={{ transform: "translateY(-52px) scale(.8)", transformOrigin: `${C}px ${Y}px` }}>
        <div style={{ ...word, top: Y - 345, fontSize: 335, color: "#fff", clipPath: `inset(-200px 0 -200px ${100 - 100 * ramp(f, NAME, NAME + 24)}%)`, filter: `drop-shadow(0 0 ${40 + 20 * breath}px rgba(122,92,255,.5)) blur(${12 * (1 - ramp(f, NAME, NAME + 20))}px)` }} dir="rtl">ليش</div>
        <div style={{ ...word, top: Y - 20, fontSize: 350, opacity: Math.min(1, Math.max(0, tech * 1.6)), transform: `translateY(${(1 - tech) * 130}px) scale(${0.6 + 0.4 * tech})` }} dir="rtl">
          <span style={{ display: "inline-block", padding: "40px 40px 80px", backgroundImage: `linear-gradient(90deg, #3f97ff 8%, #8a6dff 50%, ${PINK} 92%)`, WebkitBackgroundClip: "text", color: "transparent" }}>تك</span>
        </div>
        </AbsoluteFill>
        <div dir="ltr" style={{ ...word, top: Y + 254, fontSize: 112, letterSpacing: "-0.02em" }}>
          {[..."Leesh.tech"].map((c, i) => {
            const k = pop(f, 84 + i * 3);
            const tail = i >= 5;
            const shade = ["#3f97ff", "#6a80ff", "#8a6dff", "#c556c6", PINK][i - 5];
            return <span key={i} style={{ display: "inline-block", color: tail ? shade : "#fff", opacity: Math.min(1, Math.max(0, k * 1.5)), transform: `translateY(${(1 - k) * 60}px)`, filter: tail ? undefined : "drop-shadow(0 0 14px rgba(122,92,255,.45))" }}>{c}</span>;
          })}
        </div>
        <div style={{ position: "absolute", left: C - R, top: Y - R, width: 2 * R, height: 2 * R, borderRadius: "50%", overflow: "hidden" }}>
          <div style={{ position: "absolute", left: R + glint - 90, top: -200, width: 180, height: 1400, transform: "rotate(18deg)", background: "linear-gradient(90deg, transparent, rgba(255,255,255,.5), transparent)", mixBlendMode: "overlay" }} />
          <div style={{ position: "absolute", left: R + glint - 30, top: -200, width: 60, height: 1400, transform: "rotate(18deg)", background: "linear-gradient(90deg, transparent, rgba(255,255,255,.22), transparent)" }} />
        </div>
      </AbsoluteFill>
    </AbsoluteFill>
  );
};

registerRoot(() => <Composition id="logo" component={Logo} width={1080} height={1920} fps={60} durationInFrames={240} />);
