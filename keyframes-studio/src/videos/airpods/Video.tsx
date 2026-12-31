import React from "react";
import { AbsoluteFill, Easing, Img, OffthreadVideo, interpolate, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { CountUp, useSpring } from "../../components/Motion";
import type { VideoDef } from "../../components/VoiceVideo";
import { isArabic } from "../../lib/text";
import { theme } from "../../lib/theme";
import { beat, type SceneProps, type VoiceTrack } from "../../lib/words";
import voice from "./voice.json";

// Real pictures and clips from apple.com/jo; graphics in the same quiet style.
const f = (s: string) => staticFile(`airpods/${s}`);
const INK = "#1d1d1f";
const LIGHT = "#f5f5f7";
const PAPER = "#f3f2f5"; // the exact background of Apple's product clips
const GREY = "#6e6e73";
const RED = "#ff375f";
const GRADIENT = "linear-gradient(90deg, #2997ff, #a259ff 55%, #ff5c8a)";
const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const abs: React.CSSProperties = { position: "absolute" };

const Page: React.FC<{ bg: string; children: React.ReactNode }> = ({ bg, children }) => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const enter = interpolate(frame, [0, 16], [1.07, 1], { ...clamp, easing: Easing.out(Easing.cubic) });
  return (
    <AbsoluteFill style={{ background: bg, overflow: "hidden" }}>
      <AbsoluteFill style={{ transform: `scale(${enter * interpolate(frame, [0, durationInFrames], [1, 1.035])})` }}>{children}</AbsoluteFill>
      <div dir="rtl" style={{ ...abs, left: 60, top: 1640, fontFamily: theme.font, fontWeight: 600, fontSize: 26, color: "#86868b" }}>الصور: Apple</div>
    </AbsoluteFill>
  );
};

const Text: React.FC<{ at?: number; x?: number; y: number; w?: number; size?: number; color?: string; weight?: number; gradient?: boolean; children: React.ReactNode }> = ({
  at = -60, x = 540, y, w = 960, size = 60, color = INK, weight = 800, gradient, children,
}) => {
  const s = useSpring(at);
  return (
    <div
      dir={typeof children === "string" && !isArabic(children) ? "ltr" : "rtl"}
      style={{
        ...abs, left: x - w / 2, width: w, top: y, textAlign: "center", fontFamily: theme.font, fontWeight: weight, fontSize: size, lineHeight: 1.4, color,
        opacity: Math.min(1, s * 1.3), transform: `translateY(${(1 - s) * 50}px)`,
        ...(gradient ? { backgroundImage: GRADIENT, WebkitBackgroundClip: "text", color: "transparent" } : {}),
      }}
    >
      {children}
    </div>
  );
};

// One of Apple's clips, stretched to fit the scene so it never freezes on its last frame.
const Clip: React.FC<{ src: string; seconds: number; from?: number; style: React.CSSProperties }> = ({ src, seconds, from = 0, style }) => {
  const { durationInFrames, fps } = useVideoConfig();
  const rate = Math.min(1, (seconds - from - 0.1) / (durationInFrames / fps));
  return <OffthreadVideo muted src={f(src)} startFrom={Math.round(from * fps)} playbackRate={rate} style={{ ...abs, ...style }} />;
};

const Heart: React.FC<{ x: number; y: number; size: number; at: number; color?: string }> = ({ x, y, size, at, color = RED }) => {
  const frame = useCurrentFrame() - at;
  if (frame < 0) return null;
  const beatAt = (d: number) => Math.exp(-(((frame % 44) - d) ** 2) / 14);
  const s = 1 + 0.2 * beatAt(4) + 0.12 * beatAt(15);
  return (
    <svg viewBox="0 0 24 24" width={size} height={size} style={{ ...abs, left: x - size / 2, top: y - size / 2, transform: `scale(${s * interpolate(frame, [0, 8], [0, 1], clamp)})`, overflow: "visible" }}>
      <path fill={color} d="M12 21s-7.5-4.7-10-9.3C.4 8.300 2.200 4 6.200 4 8.800 4 10.800 5.500 12 7.400 13.200 5.500 15.200 4 17.800 4c4 0 5.800 4.300 4.200 7.700C19.500 16.300 12 21 12 21z" />
    </svg>
  );
};

// A heart trace drawn from left to right, one beat every 44 frames like the heart above.
const Trace: React.FC<{ at: number; y: number; }> = ({ at, y }) => {
  const frame = useCurrentFrame() - at;
  if (frame < 0) return null;
  const pts = Array.from({ length: 271 }, (_, i) => {
    const p = (i * 4) % 360;
    const v = p < 150 ? 0 : p < 168 ? -(p - 150) * 1.4 : p < 186 ? -25 + (p - 168) * 11 : p < 212 ? 173 - (p - 186) * 11 : p < 226 ? -113 + (p - 212) * 8 : 0;
    return `${i * 4},${(y - v).toFixed(1)}`;
  }).join(" ");
  const head = interpolate(frame, [0, 50], [0, 1080], { ...clamp, easing: Easing.out(Easing.quad) });
  return (
    <svg width={1080} height={1920} style={{ ...abs, left: 0, top: 0 }}>
      <clipPath id="trace"><rect x={0} y={0} width={head} height={1920} /></clipPath>
      <polyline clipPath="url(#trace)" points={pts} fill="none" stroke={RED} strokeWidth={9} strokeLinejoin="round" strokeLinecap="round" style={{ filter: "drop-shadow(0 0 18px rgba(255,55,95,.8))" }} />
    </svg>
  );
};

const Hook: React.FC<SceneProps> = ({ track, sceneStart }) => {
  const frame = useCurrentFrame();
  const chip = beat(track, "نفس", sceneStart);
  const but = beat(track, "بس", sceneStart);
  const pulse = beat(track, "بتقيس", sceneStart);
  const c = useSpring(chip);
  const inn = interpolate(frame, [0, 16], [0, 1], { ...clamp, easing: Easing.out(Easing.back(1.3)) });
  const dark = interpolate(frame, [but, but + 8], [1, 0.32], clamp);
  const lift = Math.sin(frame / 26) * 9;
  const kick = interpolate(frame - pulse, [0, 5, 16], [0, 1, 0], clamp);
  return (
    <Page bg="#000">
      <div style={{ ...abs, inset: 0, background: `radial-gradient(circle at 50% 55%, rgba(255,55,95,${0.16 * (1 - dark) + 0.5 * kick}), transparent 60%)` }} />
      <Img src={f("five-case.png")} style={{ ...abs, width: 410, right: 60 - (1 - inn) * 330, top: 600 + lift, opacity: dark }} />
      <Img src={f("pro-case.png")} style={{ ...abs, width: 470, left: 50 - (1 - inn) * 330, top: 560 - lift, opacity: dark }} />
      {frame < but + 6 ? (
        <div style={{ ...abs, left: 540 - 130, top: 1150, width: 260, height: 260, borderRadius: 58, transform: `scale(${c})`, background: GRADIENT, padding: 7, boxShadow: "0 0 90px rgba(162,89,255,.65)" }}>
          <div style={{ width: "100%", height: "100%", borderRadius: 52, background: "#0b0b0d", display: "flex", alignItems: "center", justifyContent: "center", fontFamily: theme.font, fontWeight: 800, fontSize: 112, color: "#fff" }}>H2</div>
        </div>
      ) : null}
      <Trace at={pulse} y={1290} />
      <Heart at={pulse} x={540} y={830} size={330} />
    </Page>
  );
};

const Dance: React.FC<SceneProps> = () => (
  <Page bg="#000">
    <Clip src="dance.mp4" seconds={6.36} style={{ width: 1080, height: 1920, objectFit: "cover" }} />
    <div style={{ ...abs, inset: 0, background: "linear-gradient(rgba(0,0,0,.72), rgba(0,0,0,.45) 24%, transparent 38%)" }} />
  </Page>
);

const NewOne: React.FC<SceneProps> = () => {
  const frame = useCurrentFrame();
  const s = useSpring(0);
  return (
    <Page bg={LIGHT}>
      <Img src={f("five-case.png")} style={{ ...abs, width: 700, left: 190, top: 560 + (1 - s) * 260 + Math.sin(frame / 24) * 8 }} />
      <Text at={8} y={1390} size={46} color={GREY} weight={600}>الإصدار الجديد</Text>
    </Page>
  );
};

const ProOne: React.FC<SceneProps> = () => (
  <Page bg={PAPER}>
    <Clip src="hero.mp4" seconds={1.9} style={{ width: 1340, height: 1340, left: -130, top: 420 }} />
    <Text at={8} y={1440} size={46} color={GREY} weight={600}>آخر إصدار Pro</Text>
  </Page>
);

const Tile: React.FC<{ at: number; y: number; h: number; bg?: string; children: React.ReactNode }> = ({ at, y, h, bg = "#161617", children }) => {
  const s = useSpring(at);
  return (
    <div style={{ ...abs, left: 70, width: 940, top: y, height: h, borderRadius: 64, overflow: "hidden", background: bg, opacity: Math.min(1, s * 1.4), transform: `translateY(${(1 - s) * 160}px) scale(${0.94 + 0.06 * s})` }}>{children}</div>
  );
};

const Same: React.FC<SceneProps> = ({ track, sceneStart }) => {
  const frame = useCurrentFrame();
  return (
    <Page bg="#000">
      <Tile at={4} y={540} h={500}>
        <Img src={f("anc.jpg")} style={{ ...abs, height: 500 * 1.1, left: -30 - frame * 0.25, top: -20 }} />
        <div style={{ ...abs, right: 60, top: 170, fontFamily: theme.font, fontWeight: 800, fontSize: 82, lineHeight: 1.4, color: "#fff", direction: "rtl" }}>عزل ضجة</div>
      </Tile>
      <Tile at={beat(track, "ونفس", sceneStart)} y={1075} h={440}>
        <Img src={f("drop.png")} style={{ ...abs, width: 230, right: 110, top: 100 + Math.sin(frame / 14) * 8 }} />
        <div style={{ ...abs, left: 80, top: 90, fontFamily: theme.font, fontWeight: 800, fontSize: 170, lineHeight: 1.1, backgroundImage: GRADIENT, WebkitBackgroundClip: "text", color: "transparent" }}>IP57</div>
        <div dir="rtl" style={{ ...abs, left: 80, top: 292, fontFamily: theme.font, fontWeight: 600, fontSize: 40, lineHeight: 1.4, color: "#a1a1a6" }}>مي، عرق، وغبار</div>
      </Tile>
    </Page>
  );
};

const Quiet: React.FC<SceneProps> = ({ track, sceneStart }) => {
  const frame = useCurrentFrame();
  const at = beat(track, "تلات", sceneStart);
  const s = useSpring(at);
  const hum = frame < at ? 1 + 0.03 * Math.sin(frame / 2.2) + 0.03 * Math.sin(frame / 5) : 1 + 0.02 * Math.exp(-(frame - at) / 8);
  return (
    <Page bg={LIGHT}>
      <Img src={f("ring.jpg")} style={{ ...abs, width: 1080, left: 0, top: 10 - 200 * s, transform: `scale(${hum * (1 - 0.14 * s)})`, maskImage: "linear-gradient(90deg, transparent, #000 7%, #000 93%, transparent)", WebkitMaskImage: "linear-gradient(90deg, transparent, #000 7%, #000 93%, transparent)" }} />
      <div style={{ ...abs, left: 0, right: 0, top: 1210, textAlign: "center", fontFamily: theme.font, fontWeight: 800, fontSize: 250, lineHeight: 1.1, transform: `scale(${s})`, backgroundImage: GRADIENT, WebkitBackgroundClip: "text", color: "transparent", backgroundSize: "600px", backgroundPosition: "center" }}>3x</div>
      <Text at={at + 6} y={1490} size={42} color={GREY} weight={600}>لحد 3 أضعاف مقارنة بـ AirPods 5، حسب Apple</Text>
    </Page>
  );
};

const Bar: React.FC<{ at: number; y: number; name: string; hours: number; color: string; note: string }> = ({ at, y, name, hours, color, note }) => {
  const frame = useCurrentFrame();
  const w = interpolate(frame - at, [0, 40], [0, (900 * hours) / 8], { ...clamp, easing: Easing.out(Easing.cubic) });
  return (
    <>
      <Text at={at - 4} x={540} w={900} y={y - 86} size={52} color="#fff">{name}</Text>
      <div style={{ ...abs, left: 90, width: 900, top: y, height: 170, borderRadius: 48, background: "rgba(255,255,255,.18)" }} />
      <div style={{ ...abs, right: 90, width: w, top: y, height: 170, borderRadius: 48, background: color, overflow: "hidden" }}>
        <div dir="rtl" style={{ ...abs, right: 44, top: 22, display: "flex", gap: 18, alignItems: "baseline", whiteSpace: "nowrap", color: "#07402e", fontFamily: theme.font, fontWeight: 800, fontSize: 60, lineHeight: 1.4 }}>
          <CountUp at={at} value={hours} style={{ fontSize: 100, color: "#07402e", lineHeight: 1.2 }} />
          <span>ساعات</span>
        </div>
      </div>
      <Text at={at + 14} x={540} w={900} y={y + 184} size={36} color="#e6fff3" weight={600}>{note}</Text>
    </>
  );
};

const Battery: React.FC<SceneProps> = ({ track, sceneStart }) => (
  <Page bg="#0b5a42">
    <Clip src="battery.mp4" seconds={6.2} style={{ width: 1240, height: 1933, left: -80, top: 0, objectFit: "cover", filter: "brightness(.5) saturate(1.6)" }} />
    <Bar at={beat(track, "خمس", sceneStart)} y={700} name="AirPods 5" hours={5} color="#ffffff" note="مع علبة الشحن اللاسلكي (4 مع العادية)" />
    <Bar at={beat(track, "والبرو", sceneStart)} y={1170} name="AirPods Pro 3" hours={8} color="#7dffb8" note="بشحنة وحدة، والعزل شغّال" />
  </Page>
);

const Tips: React.FC<SceneProps> = ({ track, sceneStart }) => {
  const at = beat(track, "خمس", sceneStart);
  return (
    <Page bg={PAPER}>
      <Clip src="fit.mp4" seconds={3.2} style={{ width: 1080, height: 1080, left: 0, top: 440, maskImage: "linear-gradient(#000 82%, transparent)", WebkitMaskImage: "linear-gradient(#000 82%, transparent)" }} />
      {["XXS", "XS", "S", "M", "L"].map((n, i) => <Size key={n} at={at + i * 7} x={170 + i * 185} r={52 + i * 9} name={n} />)}
    </Page>
  );
};

const Size: React.FC<{ at: number; x: number; r: number; name: string }> = ({ at, x, r, name }) => {
  const s = useSpring(at);
  return (
    <div style={{ ...abs, left: x - r, top: 1470 - r, width: r * 2, height: r * 2, borderRadius: "50%", transform: `scale(${s})`, background: "#fff", border: "4px solid #0071e3", boxShadow: "0 14px 34px rgba(0,0,0,.12)", display: "flex", alignItems: "center", justifyContent: "center", fontFamily: theme.font, fontWeight: 800, fontSize: r * 0.6, color: INK }}>{name}</div>
  );
};

const Light: React.FC<SceneProps> = ({ track, sceneStart }) => {
  const frame = useCurrentFrame();
  const at = beat(track, "وأخف", sceneStart);
  return (
    <Page bg="#000">
      <Img src={f("five-ear.jpg")} style={{ ...abs, height: 1920 * 1.12, left: -1130 - frame * 0.4, top: -130 }} />
      <div style={{ ...abs, inset: 0, background: "linear-gradient(rgba(0,0,0,.6), rgba(0,0,0,.25) 26%, transparent 40%, transparent 58%, rgba(0,0,0,.8) 78%)" }} />
      <Weight at={at} x={760} value={4.3} digits={1} name="AirPods 5" color="#fff" />
      <Weight at={at + 8} x={320} value={5.55} digits={2} name="AirPods Pro 3" color="#c7c7cc" />
    </Page>
  );
};

const Weight: React.FC<{ at: number; x: number; value: number; digits: number; name: string; color: string }> = ({ at, x, value, digits, name, color }) => (
  <>
    <Text at={at} x={x} w={440} y={1290} size={100} color={color}>{value.toFixed(digits)}</Text>
    <Text at={at} x={x} w={440} y={1415} size={42} color={color} weight={600}>غرام للسماعة</Text>
    <Text at={at} x={x} w={440} y={1480} size={42} color={color}>{name}</Text>
  </>
);

const Who: React.FC<SceneProps> = ({ track, sceneStart }) => (
  <Page bg="#000">
    <Img src={f("five-case.png")} style={{ ...abs, width: 410, right: 60, top: 600, opacity: 0.32 }} />
    <Img src={f("pro-case.png")} style={{ ...abs, width: 470, left: 50, top: 560, opacity: 0.32 }} />
    <Trace at={beat(track, "ومين", sceneStart)} y={1290} />
    <Heart at={beat(track, "ومين", sceneStart)} x={540} y={830} size={330} />
  </Page>
);

const Pulse: React.FC<SceneProps> = ({ track, sceneStart }) => {
  const at = beat(track, "نبضك", sceneStart);
  const s = useSpring(at);
  return (
    <Page bg={PAPER}>
      <Clip src="heart.mp4" seconds={5.46} from={0.8} style={{ width: 1180, height: 1180, left: -70, top: 420, maskImage: "linear-gradient(#000 76%, transparent 94%)", WebkitMaskImage: "linear-gradient(#000 76%, transparent 94%)" }} />
      <div style={{ ...abs, left: 290, top: 1340, width: 500, height: 170, borderRadius: 85, background: "#000", transform: `scale(${s})` }}>
        <Heart at={at} x={110} y={86} size={92} />
        <div dir="rtl" style={{ ...abs, right: 56, top: 40, fontFamily: theme.font, fontWeight: 800, fontSize: 58, lineHeight: 1.4, color: "#fff" }}>نبض القلب</div>
      </div>
    </Page>
  );
};

const Hearing: React.FC<SceneProps> = ({ track, sceneStart }) => {
  const frame = useCurrentFrame();
  const at = beat(track, "فحص", sceneStart);
  return (
    <Page bg={LIGHT}>
      <Img src={f("hearing.jpg")} style={{ ...abs, height: 1000, left: -790, top: 500, maskImage: "linear-gradient(#000 90%, transparent)", WebkitMaskImage: "linear-gradient(#000 90%, transparent)" }} />
      {[0, 1, 2].map((i) => {
        const p = ((frame + i * 22) % 66) / 66;
        return <div key={i} style={{ ...abs, left: 450 - 170 - 150 * p, top: 995 - 170 - 150 * p, width: 340 + 300 * p, height: 340 + 300 * p, borderRadius: "50%", border: "6px solid #2997ff", opacity: (1 - p) * 0.7 }} />;
      })}
      <Text at={at + 6} y={1510} size={42} color={GREY} weight={600}>مش متوفر بكل الدول</Text>
    </Page>
  );
};

const Pick: React.FC<SceneProps> = ({ track, sceneStart }) => {
  const two = beat(track, "بدك", sceneStart, 2);
  return (
    <Page bg="#000">
      <Tile at={4} y={540} h={470}>
        <Img src={f("five-case.png")} style={{ ...abs, width: 330, right: 60, top: 52 }} />
        <Choice name="AirPods 5" lines={["أخف", "بدون سيليكون"]} />
      </Tile>
      <Tile at={two} y={1045} h={470}>
        <Img src={f("pro-case.png")} style={{ ...abs, width: 350, right: 50, top: 46 }} />
        <Choice name="AirPods Pro 3" lines={["عزل أقوى", "8 ساعات بطارية"]} />
      </Tile>
    </Page>
  );
};

const Choice: React.FC<{ name: string; lines: string[] }> = ({ name, lines }) => (
  <div dir="rtl" style={{ ...abs, left: 50, top: 100, width: 440, fontFamily: theme.font, fontWeight: 600, fontSize: 46, lineHeight: 1.55, color: "#a1a1a6" }}>
    <div style={{ fontWeight: 800, fontSize: 58, color: "#fff", whiteSpace: "nowrap" }}>{name}</div>
    {lines.map((l) => <div key={l}>{l}</div>)}
  </div>
);

const End: React.FC<SceneProps> = () => {
  const frame = useCurrentFrame();
  const lift = Math.sin(frame / 22) * 10;
  return (
    <Page bg={LIGHT}>
      <Img src={f("five-case.png")} style={{ ...abs, width: 410, right: 60, top: 600 + lift }} />
      <Img src={f("pro-case.png")} style={{ ...abs, width: 470, left: 50, top: 560 - lift }} />
      <Text at={6} x={775} w={460} y={1100} size={52}>AirPods 5</Text>
      <Text at={10} x={290} w={460} y={1100} size={52}>AirPods Pro 3</Text>
      <Text at={20} y={1290} size={76} color="#0071e3">جاوبنا بالتعليقات</Text>
    </Page>
  );
};

export const video: VideoDef = {
  id: "airpods",
  slug: "airpods",
  track: voice as VoiceTrack,
  effects: "sfx-voice.wav",
  clean: { new: "dark", pro: "dark", quiet: "dark", battery: "mint", tips: "dark", pulse: "dark", hearing: "dark", end: "dark" },
  keywords: ["الشريحة", "قلبك", "إلك", "ضجة", "المي", "أقوى", "تلات", "البطارية", "خمس", "تمانية", "سيليكون", "وأخف", "نبضك", "سمع", "خفيف", "هدوء", "البرو", "بتختار"],
  scenes: [
    { id: "hook", anchor: "هالسماعتين", component: Hook },
    { id: "dance", anchor: "طيب", component: Dance },
    { id: "new", anchor: "AirPods 5", component: NewOne },
    { id: "pro", anchor: "ولا", component: ProOne },
    { id: "same", anchor: "شوف", component: Same },
    { id: "quiet", anchor: "بس", component: Quiet },
    { id: "battery", anchor: "البطارية", component: Battery },
    { id: "tips", anchor: "البرو", component: Tips },
    { id: "light", anchor: "وAirPods 5", component: Light },
    { id: "who", anchor: "طيب", component: Who },
    { id: "pulse", anchor: "البرو", component: Pulse },
    { id: "hearing", anchor: "وفيها", component: Hearing },
    { id: "pick", anchor: "يعني", component: Pick },
    { id: "end", anchor: "وإنت", component: End },
  ],
};
