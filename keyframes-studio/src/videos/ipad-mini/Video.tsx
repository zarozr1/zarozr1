import React from "react";
import { AbsoluteFill, Easing, Img, OffthreadVideo, interpolate, random, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { useSpring } from "../../components/Motion";
import type { VideoDef } from "../../components/VoiceVideo";
import { isArabic } from "../../lib/text";
import { theme } from "../../lib/theme";
import { beat, toFrame, type SceneProps, type VoiceTrack } from "../../lib/words";
import voice from "./voice.json";

// Black stage, Apple's own pictures and clips, and light that jumps with every spoken word.
const f = (s: string) => staticFile(`ipad-mini/${s}`);
const BLUE = "#2f8dff";
const VIOLET = "#7a5cff";
const WARM = "#ff6a3d";
const GREEN = "#30e07a";
const GREY = "#a1a1a6";
const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const out = Easing.out(Easing.cubic);
const abs: React.CSSProperties = { position: "absolute" };
const ramp = (frame: number, a: number, b: number, from = 0, to = 1) => interpolate(frame, [a, b], [from, to], { ...clamp, easing: out });

// 1 when a word starts, then it dies away: this is what ties the light to the voice.
const usePulse = (track: VoiceTrack, sceneStart: number) => {
  const now = useCurrentFrame() + sceneStart;
  const last = track.words.filter((w) => toFrame(w.start) <= now).at(-1);
  return last ? Math.exp(-(now - toFrame(last.start)) / 11) : 0;
};

const Dust: React.FC<{ color: string }> = ({ color }) => {
  const frame = useCurrentFrame();
  return (
    <>
      {Array.from({ length: 22 }, (_, i) => {
        const r = (k: string) => random(`${k}${i}`);
        const size = 3 + r("s") * 7;
        const y = (((r("y") * 1920 - frame * (0.4 + r("v"))) % 1920) + 1920) % 1920;
        return <div key={i} style={{ ...abs, left: r("x") * 1080 + Math.sin(frame / 50 + i) * 20, top: y, width: size, height: size, borderRadius: "50%", background: color, opacity: 0.12 + 0.3 * r("o") * (0.5 + 0.5 * Math.sin(frame / 18 + i * 2)), filter: `blur(${r("b") * 3}px)` }} />;
      })}
    </>
  );
};

const Stage: React.FC<SceneProps & { color?: string; color2?: string; flash?: boolean; children: React.ReactNode }> = ({ track, sceneStart, color = BLUE, color2 = VIOLET, flash = true, children }) => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const pulse = usePulse(track, sceneStart);
  const drift = Math.sin(frame / 40) * 90;
  return (
    <AbsoluteFill style={{ background: "#000", overflow: "hidden" }}>
      <div style={{ ...abs, left: -160 + drift, top: 520, width: 1000, height: 1000, borderRadius: "50%", background: `radial-gradient(circle, ${color}, transparent 66%)`, opacity: 0.2 + 0.24 * pulse, transform: `scale(${1 + 0.1 * pulse})` }} />
      <div style={{ ...abs, left: 330 - drift, top: 860, width: 900, height: 900, borderRadius: "50%", background: `radial-gradient(circle, ${color2}, transparent 66%)`, opacity: 0.16 + 0.18 * pulse }} />
      <Dust color={color} />
      <AbsoluteFill style={{ transform: `scale(${ramp(frame, 0, 18, 1.12, 1) * interpolate(frame, [0, durationInFrames], [1, 1.04])})` }}>{children}</AbsoluteFill>
      <div style={{ ...abs, inset: 0, background: "#fff", opacity: flash ? ramp(frame, 0, 9, 0.22, 0) : 0 }} />
      <div dir="rtl" style={{ ...abs, left: 60, top: 1640, fontFamily: theme.font, fontWeight: 600, fontSize: 26, color: "#77777c" }}>الصور: Apple</div>
    </AbsoluteFill>
  );
};

const Text: React.FC<{ at?: number; x?: number; y: number; w?: number; size?: number; color?: string; weight?: number; children: React.ReactNode; ltr?: boolean }> = ({ at = -60, x = 540, y, w = 960, size = 44, color = GREY, weight = 600, children, ltr }) => {
  const s = useSpring(at);
  return (
    <div dir={ltr || (typeof children === "string" && !isArabic(children)) ? "ltr" : "rtl"} style={{ ...abs, left: x - w / 2, width: w, top: y, textAlign: "center", fontFamily: theme.font, fontWeight: weight, fontSize: size, lineHeight: 1.4, color, opacity: Math.min(1, s * 1.3), transform: `translateY(${(1 - s) * 50}px)` }}>
      {children}
    </div>
  );
};

// Big metal-bright letters with a glint that keeps travelling across them.
const Shine: React.FC<{ at: number; y: number; size: number; colors?: string; children: React.ReactNode; rtl?: boolean }> = ({ at, y, size, colors = "#5ab0ff, #ffffff, #a58bff", children, rtl }) => {
  const frame = useCurrentFrame();
  const s = useSpring(at);
  if (frame < at) return null;
  return (
    <div style={{ ...abs, left: 0, right: 0, top: y, display: "flex", justifyContent: "center", transform: `scale(${1.7 - 0.7 * s})`, opacity: Math.min(1, s * 1.5), filter: `blur(${Math.max(0, 1 - s) * 16}px)` }}>
      <span dir={rtl ? "rtl" : "ltr"} style={{ fontFamily: theme.font, fontWeight: 800, fontSize: size, lineHeight: 1.25, whiteSpace: "nowrap", padding: "0 20px", backgroundImage: `linear-gradient(100deg, ${colors}, ${colors.split(",")[0]})`, backgroundSize: "220% 100%", backgroundPosition: `${120 - (frame - at) * 1.1}% 0`, WebkitBackgroundClip: "text", color: "transparent" }}>{children}</span>
    </div>
  );
};

const Ring: React.FC<{ at: number; x?: number; y: number; color?: string; size?: number }> = ({ at, x = 540, y, color = "#fff", size = 1300 }) => {
  const p = ramp(useCurrentFrame(), at, at + 38);
  if (p <= 0 || p >= 1) return null;
  return <div style={{ ...abs, left: x - (size * p) / 2, top: y - (size * p) / 2, width: size * p, height: size * p, borderRadius: "50%", border: `${10 * (1 - p) + 1}px solid ${color}`, opacity: 1 - p }} />;
};

const Line: React.FC<SceneProps> = (p) => {
  const frame = useCurrentFrame();
  const hand = beat(p.track, "هاد", p.sceneStart);
  const flip = beat(p.track, "آيباد", p.sceneStart) - 8;
  // Apple's clip: the edge alone, a hand takes it (frames 1-56), then it turns to face us.
  const n = frame < hand ? 1 : frame < flip ? Math.min(56, 1 + frame - hand) : Math.min(178, 56 + frame - flip);
  const sweep = ((frame + 30) % 62) / 62;
  const no = beat(p.track, "مش", p.sceneStart);
  const shake = frame > no && frame < no + 24 ? Math.sin((frame - no) * 1.3) * 12 * (1 - (frame - no) / 24) : 0;
  const turned = ramp(frame, flip + 10, flip + 40);
  return (
    <Stage {...p} flash={false}>
      <div style={{ ...abs, inset: 0, transform: `translateX(${shake}px) scale(${1 + 0.05 * turned})`, transformOrigin: "50% 55%" }}>
        <div style={{ ...abs, left: 150, top: 560, width: 800, height: 900, borderRadius: "50%", background: "radial-gradient(circle, rgba(47,141,255,.75), transparent 65%)", opacity: turned }} />
        <Img src={f(`hero/${String(n).padStart(3, "0")}.jpg`)} style={{ ...abs, left: 0, top: 420, width: 1080, mixBlendMode: "lighten" }} />
        {frame < flip ? (
          <>
            <div style={{ ...abs, left: 545, top: 470, width: 8, height: 1060, background: "#cfe4ff", filter: "blur(14px)", opacity: 0.55 + 0.45 * Math.sin(frame / 7) }} />
            <div style={{ ...abs, left: 549 - 60, top: 440 + 1040 * sweep, width: 120, height: 160, borderRadius: "50%", background: "radial-gradient(circle, #fff, rgba(120,180,255,.5) 30%, transparent 70%)", mixBlendMode: "screen", opacity: Math.sin(Math.PI * sweep) }} />
          </>
        ) : null}
      </div>
      <Ring at={flip + 16} y={1050} color="#9cc8ff" />
      <Ring at={flip + 24} y={1050} color="#a58bff" size={1700} />
    </Stage>
  );
};

const Thin: React.FC<SceneProps> = (p) => {
  const frame = useCurrentFrame();
  const air = beat(p.track, "iPhone Air", p.sceneStart);
  const close = ramp(frame, 4, 34);
  const inn = ramp(frame, 0, 26);
  const gap = 26 + (1 - close) * 260;
  const bar = (y: number): React.CSSProperties => ({ ...abs, left: 0, width: 760, top: y, height: 4, background: `linear-gradient(90deg, transparent, ${BLUE} 12%, #fff 55%, ${BLUE})`, boxShadow: `0 0 26px ${BLUE}` });
  return (
    <Stage {...p}>
      <Img src={f("edge.png")} style={{ ...abs, width: 1500, left: -60 + (1 - inn) * 700, top: 600 }} />
      <div style={bar(846 - gap)} />
      <div style={bar(846 + gap)} />
      <Shine at={14} y={1060} size={200}>5.4 mm</Shine>
      <Text at={air} y={1350} size={56} color="#d8d8de">iPhone Air: 5.64 مم</Text>
    </Stage>
  );
};

const Weight: React.FC<SceneProps> = (p) => {
  const frame = useCurrentFrame();
  const at = beat(p.track, "أخف", p.sceneStart);
  const lift = ramp(frame, at - 6, at + 60);
  const inn = ramp(frame, 0, 28);
  const grams = Math.round(interpolate(frame, [at, at + 46], [293, 255], { ...clamp, easing: Easing.inOut(Easing.cubic) }));
  return (
    <Stage {...p} color={VIOLET} color2={BLUE}>
      <div style={{ ...abs, left: 0, top: 0, width: 1080, height: 1920, perspective: 1600 }}>
        <Img src={f("hand.png")} style={{ ...abs, width: 1270, left: -230 - (1 - inn) * 800, top: 640 - 70 * lift + Math.sin(frame / 20) * 9, transform: `rotateY(${(1 - inn) * -50 + Math.sin(frame / 34) * 5}deg) rotateZ(${-5 * lift}deg)` }} />
      </div>
      {frame >= at ? (
        <>
          <div style={{ ...abs, inset: 0, background: "linear-gradient(transparent 60%, #000 74%)" }} />
          <Shine at={at} y={1300} size={190} rtl>{`${grams} غرام`}</Shine>
          <Text at={at + 40} y={1540} size={42}>اللي قبله: 293 غرام</Text>
        </>
      ) : null}
      {[0, 1, 2, 3, 4].map((i) => {
        const q = ((frame + i * 17) % 60) / 60;
        return frame > at ? <div key={i} style={{ ...abs, left: 220 + i * 160, top: 1300 - 420 * q, width: 5, height: 90, borderRadius: 3, background: "linear-gradient(#fff, transparent)", opacity: 0.5 * Math.sin(Math.PI * q) }} /> : null;
      })}
    </Stage>
  );
};

const Screen: React.FC<SceneProps> = (p) => {
  const frame = useCurrentFrame();
  const eight = beat(p.track, "تمانية", p.sceneStart);
  const oled = beat(p.track, "OLED", p.sceneStart);
  const s = useSpring(0);
  const on = ramp(frame, oled, oled + 10);
  const len = ramp(frame, eight, eight + 34) * (1 - ramp(frame, oled - 14, oled - 4));
  return (
    <Stage {...p} color={frame >= oled ? "#ff1f3a" : BLUE} color2={frame >= oled ? "#28c840" : VIOLET}>
      <div style={{ ...abs, left: 0, top: 0, width: 1080, height: 1920, perspective: 1500 }}>
        <div style={{ ...abs, left: 212, top: 520, width: 860, transformOrigin: "38% 45%", transform: `rotateY(${(1 - s) * 75 + Math.sin(frame / 30) * 7}deg) rotateX(${4 * Math.cos(frame / 36)}deg) scale(${1 + 0.06 * on})` }}>
          <Img src={f("photo.png")} style={{ width: 860, filter: `saturate(${0.35 + 0.95 * on}) brightness(${0.62 + 0.5 * on}) contrast(${0.85 + 0.2 * on})` }} />
          <svg width={672} height={992} style={{ ...abs, left: 0, top: 0, overflow: "visible" }}>
            <line x1={40} y1={952} x2={40 + 592 * len} y2={952 - 912 * len} stroke="#fff" strokeWidth={7} strokeLinecap="round" style={{ filter: `drop-shadow(0 0 14px ${BLUE})` }} />
          </svg>
        </div>
      </div>
      {frame < oled - 6 ? <Shine at={eight} y={1270} size={230}>8.5″</Shine> : null}
      <Ring at={oled} y={1010} color="#ff5c70" size={1900} />
      <Shine at={oled} y={1380} size={230} colors="#ff4b5f, #ffffff, #5affa0">OLED</Shine>
    </Stage>
  );
};

const Speed: React.FC<SceneProps> = (p) => {
  const frame = useCurrentFrame();
  const at = beat(p.track, "ستين", p.sceneStart);
  const s = useSpring(0);
  const count = Math.round(ramp(frame, at, at + 40, 0, 60));
  const race = (y: number, name: string, k: number, bright: boolean) => (
    <>
      <Text y={y - 74} x={540} w={860} size={42} color={bright ? "#fff" : GREY} weight={800}>{name}</Text>
      <div style={{ ...abs, left: 110, top: y, width: 860, height: 58, borderRadius: 29, background: "rgba(255,255,255,.1)" }} />
      <div style={{ ...abs, left: 110, top: y, width: 58 + 802 * k * ramp(frame, at, at + 44), height: 58, borderRadius: 29, background: bright ? `linear-gradient(90deg, ${VIOLET}, ${BLUE}, #fff)` : "#6b6b70", boxShadow: bright ? `0 0 50px ${BLUE}` : "none" }} />
    </>
  );
  return (
    <Stage {...p} color={BLUE} color2={WARM}>
      {Array.from({ length: 16 }, (_, i) => {
        const q = ((frame * (1.4 + random(`a${i}`)) + i * 40) % 90) / 90;
        const left = i % 2 === 0;
        return <div key={i} style={{ ...abs, left: left ? -300 + 640 * q : 1080 - 640 * q, top: 590 + random(`t${i}`) * 370, width: 260, height: 5, borderRadius: 3, background: left ? `linear-gradient(90deg, transparent, ${BLUE}, #fff)` : `linear-gradient(270deg, transparent, ${WARM}, #fff)`, opacity: 0.9 * Math.sin(Math.PI * q) }} />;
      })}
      <div style={{ ...abs, left: 0, top: 0, width: 1080, height: 1920, perspective: 1000 }}>
        <div style={{ ...abs, left: 370, top: 600, width: 340, height: 340, borderRadius: 64, padding: 6, background: `linear-gradient(${frame * 5}deg, ${BLUE}, #fff, ${WARM}, ${VIOLET})`, boxShadow: `0 0 ${110 + 40 * Math.sin(frame / 6)}px rgba(47,141,255,.8)`, transform: `rotateY(${(1 - s) * 180 + Math.sin(frame / 22) * 14}deg) rotateX(${Math.cos(frame / 25) * 10}deg) scale(${s})` }}>
          <div style={{ width: "100%", height: "100%", borderRadius: 58, background: "linear-gradient(145deg, #26262c, #09090b)", display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", fontFamily: theme.font, fontWeight: 800, color: "#fff", lineHeight: 1.05 }}>
            <span style={{ fontSize: 118 }}>A20</span>
            <span style={{ fontSize: 58, color: "#9cc8ff" }}>Pro</span>
          </div>
        </div>
      </div>
      <Shine at={at} y={985} size={190}>{`+${count}%`}</Shine>
      {race(1330, "A20 Pro", 1, true)}
      {race(1475, "A17 Pro", 1 / 1.6, false)}
      <Text at={at + 10} y={1545} size={34}>المعالج، لحد 60% حسب اختبار Apple</Text>
    </Stage>
  );
};

const Charge: React.FC<SceneProps> = (p) => {
  const frame = useCurrentFrame();
  const at = beat(p.track, "البطارية", p.sceneStart);
  const ten = beat(p.track, "عشر", p.sceneStart);
  const s = useSpring(0);
  const half = interpolate(frame, [at, beat(p.track, "ساعة", p.sceneStart) + 10], [0, 50], { ...clamp, easing: Easing.inOut(Easing.quad) });
  const level = half + 50 * ramp(frame, ten - 6, ten + 26);
  const top = 1010 - (1000 * level) / 100;
  const wave = (k: number, a: number) => Array.from({ length: 36 }, (_, i) => `${i * 20},${(top + Math.sin(i / 3.4 + frame / k) * a).toFixed(1)}`).join(" ");
  return (
    <Stage {...p} color={GREEN} color2="#0fb5a6">
      <div style={{ ...abs, left: 0, top: 0, width: 1080, height: 1920, perspective: 1500 }}>
        <div style={{ ...abs, left: 195, top: 540, width: 690, height: 1010, borderRadius: 62, overflow: "hidden", background: "#0a0f0c", boxShadow: `0 0 0 5px #3a3f3c, 0 0 0 9px #0d0f0e, 0 0 90px rgba(48,224,122,${0.15 + level / 250})`, transform: `rotateY(${(1 - s) * -80 + Math.sin(frame / 32) * 7}deg)` }}>
          <svg width={690} height={1010}>
            <defs><linearGradient id="juice" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stopColor="#5dffa0" /><stop offset="1" stopColor="#0b8f4a" /></linearGradient></defs>
            <polygon points={`0,1010 ${wave(9, 16)} 700,1010`} fill="#0f7a45" />
            <polygon points={`0,1010 ${wave(6, 12)} 700,1010`} fill="url(#juice)" opacity={0.9} />
            {Array.from({ length: 14 }, (_, i) => {
              const q = ((frame * 1.2 + i * 37) % 100) / 100;
              const y = 1010 - 1000 * q;
              return y > top + 24 ? <circle key={i} cx={50 + random(`c${i}`) * 590} cy={y} r={4 + random(`r${i}`) * 9} fill="#fff" opacity={0.35} /> : null;
            })}
          </svg>
        </div>
      </div>
      {frame < ten ? <Shine at={at} y={880} size={230} colors="#ffffff, #d9ffe8, #ffffff">{`${Math.round(half)}%`}</Shine> : <Shine at={ten} y={860} size={300} colors="#ffffff, #d9ffe8, #ffffff">10</Shine>}
      {frame < ten ? <Text at={at + 6} y={1170} size={64} color="#fff" weight={800}>حوالي 30 دقيقة</Text> : <Text at={ten} y={1220} size={64} color="#fff" weight={800}>ساعات</Text>}
      <Text at={at + 10} y={1575} size={34} color="#c9d6ce">{frame < ten ? "بده شاحن 35 واط، بينباع لحاله" : "تصفح Wi‑Fi أو فيديو، حسب Apple"}</Text>
    </Stage>
  );
};

const Water: React.FC<SceneProps> = (p) => {
  const frame = useCurrentFrame();
  const at = beat(p.track, "بيتحمل", p.sceneStart);
  const s = useSpring(0);
  return (
    <Stage {...p} color="#1f8bff" color2="#18c8e8">
      {Array.from({ length: 34 }, (_, i) => {
        const y = ((frame * (17 + random(`v${i}`) * 12) + random(`q${i}`) * 1700) % 1700) + 480;
        return <div key={i} style={{ ...abs, left: random(`w${i}`) * 1080, top: y, width: 4, height: 60 + random(`h${i}`) * 60, borderRadius: 3, background: "linear-gradient(transparent, #bfe3ff)", opacity: 0.55 }} />;
      })}
      <div style={{ ...abs, left: 0, top: 0, width: 1080, height: 1920, perspective: 1400 }}>
        <Img src={f("wet.png")} style={{ ...abs, width: 960, left: 60, top: 640, transform: `translateY(${(1 - s) * 500}px) rotateX(${(1 - s) * 60 + Math.sin(frame / 20) * 5}deg)`, filter: "drop-shadow(0 0 60px rgba(60,150,255,.6))" }} />
      </div>
      {Array.from({ length: 18 }, (_, i) => {
        const a = (i / 18) * Math.PI * 2;
        const q = ramp(frame, at, at + 34);
        return q > 0 && q < 1 ? <div key={i} style={{ ...abs, left: 540 + Math.cos(a) * (300 + 420 * q), top: 940 + Math.sin(a) * (220 + 420 * q) + 260 * q * q, width: 16, height: 16, borderRadius: "50%", background: "radial-gradient(circle at 30% 30%, #fff, #57b4ff)", opacity: 1 - q }} /> : null;
      })}
      <Ring at={at} y={940} color="#7cc8ff" size={1600} />
      <Shine at={at} y={1290} size={210} colors="#4db5ff, #ffffff, #42e0ff">IP67</Shine>
      <Text at={at + 8} y={1555} size={40}>متر واحد، لحد 30 دقيقة</Text>
    </Stage>
  );
};

const Who: React.FC<SceneProps> = (p) => {
  const frame = useCurrentFrame();
  const at = beat(p.track, "مين", p.sceneStart);
  const s = useSpring(0);
  const q = useSpring(at);
  return (
    <Stage {...p} color={WARM} color2={BLUE}>
      <div style={{ ...abs, left: 0, top: 0, width: 1080, height: 1920, perspective: 1400 }}>
        <Img src={f("starlight.png")} style={{ ...abs, width: 700, left: -60 - (1 - s) * 700, top: 760, transform: `rotateY(${24 - 6 * Math.sin(frame / 20)}deg)` }} />
        <Img src={f("midnight.png")} style={{ ...abs, width: 700, left: 480 + (1 - s) * 700, top: 860, transform: `rotateY(${-20 + 6 * Math.sin(frame / 20)}deg)` }} />
      </div>
      <div style={{ ...abs, inset: 0, background: "linear-gradient(transparent 62%, #000 78%)" }} />
      <div style={{ ...abs, left: 0, right: 0, top: 640, textAlign: "center", fontFamily: theme.font, fontWeight: 800, fontSize: 560, lineHeight: 1.3, color: "#fff", opacity: q, transform: `scale(${0.4 + 0.6 * q}) rotate(${Math.sin(frame / 9) * 7}deg)`, textShadow: `0 0 90px ${BLUE}` }}>؟</div>
    </Stage>
  );
};

// Three cards. The one being named grows and lights up, the others wait in the dark.
type Card = { at: number; label: string; art: React.ReactNode; bg?: string };
const Cards: React.FC<{ cards: Card[]; color: string }> = ({ cards, color }) => {
  const frame = useCurrentFrame();
  const grow = cards.map((c, i) => {
    const next = cards[i + 1]?.at ?? 1e6;
    return ramp(frame, c.at - 5, c.at + 13) * (1 - ramp(frame, next - 5, next + 13));
  });
  let y = 530;
  return (
    <>
      {cards.map((c, i) => {
        const h = 215 + 375 * grow[i];
        const top = y;
        y += h + 24;
        const inn = ramp(frame, i * 5, 20 + i * 5);
        return (
          <div key={c.label} style={{ ...abs, left: 70 + (1 - inn) * (i % 2 ? 420 : -420), top, width: 940, height: h, borderRadius: 56, overflow: "hidden", background: c.bg ?? "#fff", boxShadow: `0 0 0 ${4 * grow[i]}px ${color}, 0 0 ${100 * grow[i]}px ${color}` }}>
            {c.art}
            <div style={{ ...abs, inset: 0, background: "#000", opacity: 0.62 * (1 - grow[i]) }} />
            <div dir="rtl" style={{ ...abs, right: 34, bottom: 26, padding: "8px 34px", borderRadius: 50, background: "rgba(0,0,0,.72)", fontFamily: theme.font, fontWeight: 800, fontSize: 46 + 12 * grow[i], lineHeight: 1.4, color: "#fff" }}>{c.label}</div>
          </div>
        );
      })}
    </>
  );
};

const Home: React.FC<SceneProps> = (p) => {
  const frame = useCurrentFrame();
  const at = (w: string) => beat(p.track, w, p.sceneStart);
  const z = 1 + frame / 2600;
  return (
    <Stage {...p} color={WARM} color2="#ffb03a">
      <Cards color={WARM} cards={[
        { at: at("قراءة"), label: "قراءة", bg: "#2a2220", art: <Img src={f("read.jpg")} style={{ ...abs, width: 940, top: -150, transform: `scale(${z})` }} /> },
        { at: at("ألعاب"), label: "ألعاب", art: <Img src={f("game.jpg")} style={{ ...abs, width: 880, left: 40, top: -30, transform: `scale(${z}) rotate(${Math.sin(frame / 14) * 2}deg)` }} /> },
        { at: at("ومكالمات"), label: "مكالمات فيديو", bg: "#eef0ee", art: <Img src={f("call.png")} style={{ ...abs, width: 1040, left: -50, top: 70, transform: `scale(${z})` }} /> },
      ]} />
    </Stage>
  );
};

const Signature: React.FC<{ at: number }> = ({ at }) => {
  const d = ramp(useCurrentFrame(), at, at + 46);
  return (
    <>
      <div style={{ ...abs, inset: 0, background: "#fbfaf7" }} />
      {[0, 1, 2].map((i) => <div key={i} style={{ ...abs, left: 90, right: 90 + i * 130, top: 70 + i * 46, height: 14, borderRadius: 7, background: "#dcdad4" }} />)}
      <svg viewBox="0 0 940 590" width={940} height={590} style={{ ...abs, left: 0, top: 0 }}>
        <line x1={110} y1={450} x2={560} y2={450} stroke="#b9b6ae" strokeWidth={4} />
        <path pathLength={1} strokeDasharray={1} strokeDashoffset={1 - d} d="M130 410 C190 210 250 230 225 340 C205 440 160 430 215 350 C270 270 300 300 290 360 C285 410 330 390 350 340 C365 300 385 330 375 370 C370 410 420 390 450 330 C475 285 490 350 470 390 C455 425 520 400 600 330" fill="none" stroke="#1746c9" strokeWidth={11} strokeLinecap="round" />
      </svg>
    </>
  );
};

const Work: React.FC<SceneProps> = (p) => {
  const frame = useCurrentFrame();
  const at = (w: string) => beat(p.track, w, p.sceneStart);
  const z = 1 + frame / 2600;
  return (
    <Stage {...p} color={BLUE} color2={VIOLET}>
      <Cards color={BLUE} cards={[
        { at: at("ملاحظات"), label: "ملاحظات بالقلم", art: <Img src={f("notes.jpg")} style={{ ...abs, width: 960, left: -10, top: -30 - ramp(frame, at("ملاحظات"), at("ملاحظات") + 70) * 130, transform: `scale(${z})` }} /> },
        { at: at("توقيع"), label: "توقيع أوراق", art: <Signature at={at("توقيع")} /> },
        { at: at("وأكتر"), label: "أكتر من برنامج سوا", bg: "#dfe3ea", art: <Img src={f("windows.png")} style={{ ...abs, width: 960, left: 60, top: 40, transform: `scale(${z})` }} /> },
      ]} />
    </Stage>
  );
};

const Pencil: React.FC<SceneProps> = (p) => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const at = beat(p.track, "لحاله", p.sceneStart);
  const s = useSpring(at);
  return (
    <AbsoluteFill style={{ background: "#f5f5f7", overflow: "hidden" }}>
      <AbsoluteFill style={{ transform: `scale(${ramp(frame, 0, 18, 1.14, 1) + frame / 3000})` }}>
        <OffthreadVideo muted src={f("pencil.mp4")} playbackRate={Math.min(1, 1.8 / (durationInFrames / 60))} style={{ ...abs, left: -160, top: 330, width: 1400 }} />
      </AbsoluteFill>
      <div style={{ ...abs, inset: 0, background: "linear-gradient(#f5f5f7 18%, transparent 30%)" }} />
      <div dir="rtl" style={{ ...abs, left: 190, top: 1300, width: 700, height: 190, borderRadius: 95, background: "#ff2d46", boxShadow: "0 30px 80px rgba(255,45,70,.5)", display: "flex", alignItems: "center", justifyContent: "center", fontFamily: theme.font, fontWeight: 800, fontSize: 78, color: "#fff", opacity: Math.min(1, s * 2), transform: `scale(${2 - s}) rotate(-6deg)` }}>مش بالعلبة!</div>
      <div dir="rtl" style={{ ...abs, left: 60, top: 1640, fontFamily: theme.font, fontWeight: 600, fontSize: 26, color: "#fff", textShadow: "0 0 8px #000" }}>الصور: Apple</div>
    </AbsoluteFill>
  );
};

const Price: React.FC<SceneProps> = (p) => {
  const frame = useCurrentFrame();
  const at = beat(p.track, "ستمية", p.sceneStart);
  const s = useSpring(0);
  return (
    <Stage {...p} color="#d8a24a" color2={BLUE}>
      <div style={{ ...abs, left: 0, top: 0, width: 1080, height: 1920, perspective: 1500 }}>
        <Img src={f("midnight.png")} style={{ ...abs, width: 820, left: 130, top: 530, transform: `rotateY(${(1 - s) * 90 + Math.sin(frame / 26) * 8}deg) translateY(${Math.sin(frame / 20) * 8}px)`, maskImage: "linear-gradient(#000 70%, transparent 98%)", WebkitMaskImage: "linear-gradient(#000 70%, transparent 98%)" }} />
      </div>
      <Shine at={at} y={1240} size={250} colors="#ffcf70, #ffffff, #e9a43a">{`$${Math.round(ramp(frame, at, at + 34, 0, 699))}`}</Shine>
      <Text at={at + 8} y={1540} size={38}>بيبلّش من · أمريكا، قبل الضريبة · 128GB</Text>
    </Stage>
  );
};

const Choice: React.FC<SceneProps> = (p) => {
  const frame = useCurrentFrame();
  const a = beat(p.track, "للشغل", p.sceneStart);
  const b = beat(p.track, "للتسلية", p.sceneStart);
  const s = useSpring(0);
  const half = (y: number, img: string, label: string, color: string, on: number, dir: number) => (
    <div style={{ ...abs, left: 70 + dir * (1 - s) * 900, top: y, width: 940, height: 500, borderRadius: 60, overflow: "hidden", background: "#111114", transform: `scale(${0.95 + 0.05 * on})`, boxShadow: `0 0 0 ${6 * on}px ${color}, 0 0 ${120 * on}px ${color}` }}>
      <Img src={f(img)} style={{ ...abs, width: 620, left: 20, top: 30 + Math.sin(frame / 18 + dir) * 8 }} />
      <div style={{ ...abs, inset: 0, background: "linear-gradient(90deg, transparent 25%, rgba(0,0,0,.88) 72%)" }} />
      <div style={{ ...abs, inset: 0, background: "#000", opacity: 0.55 * (1 - on) }} />
      <div dir="rtl" style={{ ...abs, right: 60, top: 175, fontFamily: theme.font, fontWeight: 800, fontSize: 100, lineHeight: 1.4, color: "#fff" }}>{label}</div>
    </div>
  );
  return (
    <Stage {...p} color={BLUE} color2={WARM}>
      {half(540, "midnight.png", "شغل", BLUE, ramp(frame, a, a + 10) * (1 - ramp(frame, b - 4, b + 6)), 1)}
      {half(1070, "starlight.png", "تسلية", WARM, ramp(frame, b, b + 10), -1)}
    </Stage>
  );
};

const Follow: React.FC<SceneProps> = (p) => {
  const frame = useCurrentFrame();
  const press = beat(p.track, "فولو", p.sceneStart) + 14;
  const s = useSpring(0);
  const done = frame >= press + 4;
  const dip = interpolate(frame, [press - 4, press + 2, press + 16], [1, 0.86, 1], clamp);
  const finger = ramp(frame, press - 26, press - 2);
  const away = ramp(frame, press + 10, press + 34);
  const last = beat(p.track, "الجاي", p.sceneStart);
  return (
    <Stage {...p} color={done ? VIOLET : BLUE} color2={done ? "#ff3d8b" : VIOLET}>
      <Img src={f("held.png")} style={{ ...abs, width: 900, left: 90, top: 1000 + (1 - s) * 400, opacity: 0.22 }} />
      <div style={{ ...abs, left: 0, right: 0, top: 560, textAlign: "center", fontFamily: theme.font, transform: `scale(${s})` }}>
        <div dir="rtl" style={{ fontWeight: 800, fontSize: 210, lineHeight: 1.35, color: "#fff", textShadow: `0 0 90px ${done ? VIOLET : BLUE}` }}>ليش تك</div>
        <div style={{ fontWeight: 600, fontSize: 56, color: GREY }}>Leesh.tech</div>
      </div>
      <div dir="rtl" style={{ ...abs, left: 190, top: 1060, width: 700, height: 190, borderRadius: 95, display: "flex", alignItems: "center", justifyContent: "center", fontFamily: theme.font, fontWeight: 800, fontSize: 92, color: done ? "#fff" : "#000", background: done ? `linear-gradient(90deg, ${BLUE}, ${VIOLET}, #ff3d8b)` : "#fff", boxShadow: `0 0 ${done ? 130 : 60 + 30 * Math.sin(frame / 6)}px ${done ? VIOLET : "#fff"}`, transform: `scale(${s * dip * (done ? 1 + 0.025 * Math.sin((frame - press) / 7) : 1)})` }}>{done ? "صرت معنا ✓" : "فولو +"}</div>
      <Ring at={press + 2} y={1155} color="#fff" size={1500} />
      <Ring at={press + 10} y={1155} color="#ff3d8b" size={2000} />
      {Array.from({ length: 30 }, (_, i) => {
        const a = (i / 30) * Math.PI * 2 + random(`g${i}`);
        const q = ramp(frame, press + 2, press + 60);
        const d = 260 + 620 * q * (0.4 + 0.6 * random(`d${i}`));
        return q > 0 && q < 1 ? <div key={i} style={{ ...abs, left: 540 + Math.cos(a) * d, top: 1155 + Math.sin(a) * d * 0.8 + 200 * q * q, width: 18, height: 18, borderRadius: i % 2 ? 9 : 3, background: [BLUE, "#ff3d8b", "#ffcf70", "#fff"][i % 4], opacity: 1 - q, transform: `rotate(${frame * 9 + i * 40}deg)` }} /> : null;
      })}
      <svg viewBox="0 0 60 80" width={180} height={240} style={{ ...abs, left: 600 + 260 * (1 - finger) + 300 * away, top: 1180 + 420 * (1 - finger) + 900 * away, transform: `scale(${dip})`, transformOrigin: "30% 0", filter: "drop-shadow(0 14px 20px rgba(0,0,0,.6))" }}>
        <path d="M18 6c0-4 9-4 9 0v26l1-6c1-3 8-2 8 2l1 3c1-3 8-2 8 2l1 3c1-3 8-1 8 3v18c0 14-7 20-19 20-10 0-14-4-18-12L7 47c-2-4 4-8 8-3l3 4z" fill="#fff" stroke="#111" strokeWidth={2.4} strokeLinejoin="round" />
      </svg>
      <Text at={last - 14} y={1330} size={56} color="#fff" weight={800}>لا يفوتك الجهاز الجاي</Text>
    </Stage>
  );
};

export const video: VideoDef = {
  id: "ipad-mini",
  slug: "ipad-mini",
  track: voice as VoiceTrack,
  effects: "sfx-voice.wav",
  clean: { pencil: "dark", charge: "mint" },
  keywords: ["الخط", "كامل", "وأنحف", "iPhone Air", "iPad mini", "أخف", "تمانية", "OLED", "أسرع", "ستين", "البطارية", "عشر", "المي", "بيلزمه", "بالبيت", "بالشغل", "القلم", "لحاله", "ستمية", "وتسعة", "وتسعين", "للشغل", "للتسلية", "فولو", "تك", "الجاي"],
  scenes: [
    { id: "line", anchor: "شو", component: Line },
    { id: "thin", anchor: "وأنحف", component: Thin },
    { id: "weight", anchor: "iPad mini", component: Weight },
    { id: "screen", anchor: "شاشته", component: Screen },
    { id: "speed", anchor: "أسرع", component: Speed },
    { id: "charge", anchor: "نص", component: Charge },
    { id: "water", anchor: "وكمان", component: Water },
    { id: "who", anchor: "طيب", component: Who },
    { id: "home", anchor: "إلك", component: Home },
    { id: "work", anchor: "وإلك", component: Work },
    { id: "pencil", anchor: "بس", component: Pencil },
    { id: "price", anchor: "والسعر", component: Price },
    { id: "choice", anchor: "وإنت", component: Choice },
    { id: "follow", anchor: "واعمل", component: Follow },
  ],
};
