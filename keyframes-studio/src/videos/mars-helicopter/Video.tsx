import React from "react";
import { AbsoluteFill, Easing, Img, OffthreadVideo, interpolate, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { Pop, useSpring } from "../../components/Motion";
import { Badge } from "../../components/Objects";
import type { VideoDef } from "../../components/VoiceVideo";
import { theme } from "../../lib/theme";
import { beat, type SceneProps, type VoiceTrack } from "../../lib/words";
import voice from "./voice.json";

// Everything on screen is real NASA footage; graphics only explain a number.
const MARS = "#ff8a4c";
const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;

// Shade for the captions, a short flash on the cut, and what we are looking at.
const Frame: React.FC<{ picture: React.ReactNode; children?: React.ReactNode; where: string; credit?: string; dim?: number }> = ({
  picture, children, where, credit = "NASA/JPL-Caltech/ASU", dim = 0,
}) => {
  const frame = useCurrentFrame();
  return (
    <AbsoluteFill style={{ background: "#000", overflow: "hidden" }}>
      {picture}
      <AbsoluteFill style={{ background: `rgba(5,6,10,${dim})` }} />
      <AbsoluteFill style={{ background: "linear-gradient(rgba(5,6,10,0.88) 0%, rgba(5,6,10,0.72) 20%, transparent 34%, transparent 66%, rgba(5,6,10,0.7) 86%)" }} />
      <AbsoluteFill style={{ background: "#fff3e2", opacity: interpolate(frame, [0, 8], [0.22, 0], clamp) }} />
      <div style={{ position: "absolute", top: 1500, left: 70, right: 190, display: "flex", flexDirection: "column", gap: 6, fontFamily: theme.font, textShadow: "0 2px 10px #000" }}>
        <div dir="rtl" style={{ fontSize: 40, fontWeight: 800, color: "#fff", lineHeight: 1.5, textAlign: "right" }}>
          <span style={{ color: MARS }}>● </span>{where}
        </div>
        <div dir="ltr" style={{ fontSize: 25, color: "rgba(255,255,255,0.85)", textAlign: "right" }}>{credit}</div>
      </div>
      {children}
    </AbsoluteFill>
  );
};

const Clip: React.FC<{ src: string; push?: number }> = ({ src, push = 0.05 }) => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  return (
    <OffthreadVideo muted src={staticFile(`mars-helicopter/${src}.mp4`)}
      style={{ width: "100%", height: "100%", objectFit: "cover", transform: `scale(${1 + push * (frame / durationInFrames)})` }} />
  );
};

type View = { x: number; y: number; h: number }; // centre and height, as parts of the photo
// A camera move over a real photo.
const Pan: React.FC<{ src: string; w: number; ht: number; from: View; to: View }> = ({ src, w, ht, from, to }) => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const p = interpolate(frame, [0, durationInFrames], [0, 1], { easing: Easing.out(Easing.quad) });
  const v = (k: keyof View) => from[k] + (to[k] - from[k]) * p;
  const H = 1920 / v("h");
  const W = (H * w) / ht;
  const fit = (c: number, size: number, view: number) => -Math.min(Math.max(c * size - view / 2, 0), size - view);
  return (
    <Img src={staticFile(`mars-helicopter/${src}.jpg`)}
      style={{ position: "absolute", width: W, height: H, maxWidth: "none", transform: `translate(${fit(v("x"), W, 1080)}px, ${fit(v("y"), H, 1920)}px)` }} />
  );
};

const Takeoff: React.FC<SceneProps> = ({ track, sceneStart }) => (
  <Frame where="المريخ · أول طيران، نيسان 2021" picture={<Clip src="takeoff" push={0.12} />}>
    <Badge at={beat(track, "حقيقية", sceneStart)} top={1330} color={MARS} size={64}>لقطة حقيقية</Badge>
  </Frame>
);

const Name: React.FC<SceneProps> = ({ track, sceneStart }) => (
  <Frame where="إنجنيويتي على المريخ، 2023" credit="NASA/JPL-Caltech/ASU/MSSS" picture={<Pan src="close" w={2274} ht={1360} from={{ x: 0.36, y: 0.5, h: 1 }} to={{ x: 0.48, y: 0.5, h: 0.92 }} />}>
    <Badge at={beat(track, "أقل", sceneStart)} top={1300} size={96}>1.8 كيلو</Badge>
  </Frame>
);

// 100 dots of air on Earth; on Mars one is left.
const Air: React.FC<SceneProps> = ({ track, sceneStart }) => {
  const frame = useCurrentFrame();
  const show = beat(track, "الهوا", sceneStart);
  const drop = beat(track, "واحد", sceneStart);
  const mars = frame >= drop;
  return (
    <Frame where="سهل على المريخ" credit="NASA/JPL-Caltech/ASU/MSSS" dim={interpolate(frame, [show - 10, show + 10], [0, 0.3], clamp)} picture={<Pan src="hills" w={3200} ht={2400} from={{ x: 0.2, y: 0.5, h: 0.97 }} to={{ x: 0.75, y: 0.5, h: 0.9 }} />}>
      <Pop at={show} style={{ position: "absolute", top: 560, left: 190, width: 700 }}>
        <div style={{ display: "grid", gridTemplateColumns: "repeat(10, 1fr)", gap: 22 }}>
          {Array.from({ length: 100 }, (_, i) => {
            const only = i === 44;
            const gone = interpolate(frame - drop - ((i * 37) % 100) * 0.22, [0, 12], [0, 1], clamp);
            const bob = Math.sin(frame / 9 + i * 1.7) * 5;
            return (
              <div key={i} style={{
                aspectRatio: "1", borderRadius: "50%",
                background: only && mars ? MARS : "#bcd6ff",
                opacity: only ? 1 : 1 - gone * 0.9,
                transform: `translateY(${bob - (only ? 0 : gone * 26)}px) scale(${only ? 1 + 0.5 * interpolate(frame - drop, [0, 14], [0, 1], clamp) : 1 - gone * 0.55})`,
              }} />
            );
          })}
        </div>
      </Pop>
      {mars ? <Badge at={drop} top={1325} color={MARS} size={80}>هوا المريخ: 1%</Badge>
        : <Badge at={show + 4} top={1325} color="#bcd6ff" size={80}>هوا الأرض: 100%</Badge>}
    </Frame>
  );
};

const Blades: React.FC<SceneProps> = () => (
  <Frame where="المريخ · فحص المراوح قبل الطيران" picture={<Clip src="blades" />} />
);

// Which way a rotor turns: an arrow running along a flat ellipse.
const Turn: React.FC<{ y: number; dir: 1 | -1; at: number; color: string }> = ({ y, dir, at, color }) => {
  const frame = useCurrentFrame();
  const s = useSpring(at);
  const a0 = dir * (frame - at) * 0.075;
  const at_ = (a: number) => [540 + 455 * Math.cos(a), y + 62 * Math.sin(a)];
  const arc = [0, Math.PI].map((o) => {
    const pts = Array.from({ length: 22 }, (_, i) => at_(a0 + o + (dir * i * 1.9) / 21));
    const [x, yy] = pts[21];
    const [px, py] = pts[18];
    const ang = (Math.atan2(yy - py, x - px) * 180) / Math.PI;
    return { d: `M ${pts.map((p) => p.map((n) => n.toFixed(1)).join(" ")).join(" L ")}`, x, y: yy, ang };
  });
  return (
    <g opacity={Math.min(1, Math.max(0, s))} style={{ filter: "drop-shadow(0 0 8px rgba(0,0,0,0.9))" }}>
      {arc.map((p, i) => (
        <g key={i}>
          <path d={p.d} fill="none" stroke={color} strokeWidth={13} strokeLinecap="round" />
          <path d="M -30 -24 L 12 0 L -30 24 Z" fill={color} transform={`translate(${p.x} ${p.y}) rotate(${p.ang})`} />
        </g>
      ))}
    </g>
  );
};

const Rotors: React.FC<SceneProps> = ({ track, sceneStart }) => (
  <Frame where="تجربة بمختبر ناسا، بهوا متل المريخ" credit="NASA/JPL-Caltech" picture={<Clip src="lab-front" push={0} />}>
    <svg width={1080} height={1920} style={{ position: "absolute" }}>
      <Turn y={690} dir={1} at={beat(track, "وحدة", sceneStart)} color={theme.accent} />
      <Turn y={835} dir={-1} at={beat(track, "عكس", sceneStart)} color="#6fb1ff" />
    </svg>
  </Frame>
);

const Rpm: React.FC<SceneProps> = () => {
  const frame = useCurrentFrame();
  const n = Math.round(interpolate(frame, [0, 62], [0, 2400], { ...clamp, easing: Easing.out(Easing.cubic) }));
  return (
    <Frame where="تجربة بمختبر ناسا، بهوا متل المريخ" credit="NASA/JPL-Caltech" picture={<Clip src="lab-top" />}>
      <Badge at={-4} top={1330} size={92}>{`${n} لفّة بالدقيقة`}</Badge>
    </Frame>
  );
};

const Hear: React.FC<SceneProps> = ({ track, sceneStart }) => {
  const frame = useCurrentFrame();
  const at = beat(track, "صوتها", sceneStart);
  const s = useSpring(at);
  return (
    <Frame where="الطيران الرابع · سجّلته مركبة من بعد 80 متر" credit="NASA/JPL-Caltech/ASU/MSSS/LANL/CNES/CNRS/ISAE-SUPAERO" picture={<Clip src="flyby" push={0} />}>
      <div style={{ position: "absolute", top: 1130, left: 90, right: 90, height: 170, display: "flex", alignItems: "center", justifyContent: "space-between", opacity: s }}>
        {Array.from({ length: 41 }, (_, i) => {
          const far = 1 - Math.abs(i - 20) / 26;
          const h = 14 + 140 * far * Math.abs(Math.sin(frame * 0.33 + i * 0.9) * Math.sin(frame * 0.071 + i * 0.37));
          return <div key={i} style={{ width: 11, height: h * s, borderRadius: 6, background: i % 5 ? "#fff" : MARS }} />;
        })}
      </div>
      <Pop at={at + 14} from="up" style={{ position: "absolute", top: 1330, width: "100%", display: "flex", justifyContent: "center" }}>
        <div dir="rtl" style={{ fontFamily: theme.font, fontWeight: 800, fontSize: 42, lineHeight: 1.5, color: "#fff", background: "rgba(5,6,10,0.72)", padding: "4px 34px 12px", borderRadius: 22 }}>
          تسجيل حقيقي، رفعنا طبقته لتسمعه عالموبايل
        </div>
      </Pop>
    </Frame>
  );
};

const Five: React.FC<SceneProps> = ({ track, sceneStart }) => {
  const frame = useCurrentFrame();
  const at = beat(track, "لخمس", sceneStart);
  return (
    <Frame where="المريخ · أول هبوط، نيسان 2021" picture={<Clip src="landing" />}>
      <div style={{ position: "absolute", top: 480, width: "100%", display: "flex", justifyContent: "center", gap: 30 }}>
        {[0, 1, 2, 3, 4].map((i) => (
          <Pop key={i} at={at + i * 9}>
            <div style={{ width: 96, height: 96, borderRadius: "50%", background: theme.accent, transform: `translateY(${Math.sin(frame / 10 + i) * 6}px)`, boxShadow: "0 6px 24px rgba(0,0,0,0.5)" }} />
          </Pop>
        ))}
      </div>
      <Badge at={at + 10} top={620} size={70}>المخطط: 5 طيرات</Badge>
    </Frame>
  );
};

// The five planned flights, and all the ones nobody planned.
const Count: React.FC<{ n: number }> = ({ n }) => {
  const frame = useCurrentFrame();
  return (
    <>
      <div style={{ position: "absolute", top: 470, width: "100%", textAlign: "center", fontFamily: theme.font, fontWeight: 800, fontSize: 330, lineHeight: 1, color: "#fff", textShadow: "0 10px 50px rgba(0,0,0,0.85)" }}>{n}</div>
      <div style={{ position: "absolute", top: 860, left: 120, width: 840, display: "grid", gridTemplateColumns: "repeat(12, 1fr)", gap: 16 }}>
        {Array.from({ length: 72 }, (_, i) => (
          <div key={i} style={{ aspectRatio: "1", borderRadius: "50%", background: i < 5 ? theme.accent : MARS, opacity: i < n ? 1 : 0.12, transform: `scale(${i < n ? 1 + Math.sin(frame / 8 + i) * 0.05 : 0.6})` }} />
        ))}
      </div>
    </>
  );
};

const SeventyTwo: React.FC<SceneProps> = ({ track, sceneStart }) => {
  const frame = useCurrentFrame();
  const land = beat(track, "وسبعين", sceneStart);
  return (
    <Frame where="ظلها عالمريخ، من كاميرتها" credit="NASA/JPL-Caltech" dim={0.5} picture={<Clip src="shadow" />}>
      <Count n={Math.round(interpolate(frame, [0, land + 8], [5, 72], { ...clamp, easing: Easing.in(Easing.quad) }))} />
    </Frame>
  );
};

const Years: React.FC<SceneProps> = ({ track, sceneStart }) => (
  <Frame where="المريخ من فوق، من كاميرتها" credit="NASA/JPL-Caltech" picture={<Clip src="above" push={0.12} />}>
    <Badge at={beat(track, "تلات", sceneStart)} top={1290} size={76}>2021 – 2024</Badge>
  </Frame>
);

const Broken: React.FC<SceneProps> = ({ track, sceneStart }) => (
  <Frame where="صورة صوّرتها بعد آخر طيرة، 2024" credit="NASA/JPL-Caltech" picture={<Pan src="broken" w={4208} ht={3120} from={{ x: 0.62, y: 0.5, h: 1 }} to={{ x: 0.755, y: 0.5, h: 0.64 }} />}>
    <Badge at={beat(track, "انكسرت", sceneStart)} top={1320} color={theme.danger} size={64}>ظل المروحة المكسورة</Badge>
  </Frame>
);

const Small: React.FC<SceneProps> = () => (
  <Frame where="نموذج تجريبي صغير، 2014" credit="NASA/JPL-Caltech" picture={<Clip src="prototype" />} />
);
const Door: React.FC<SceneProps> = () => (
  <Frame where="المريخ · الطيران الثالث" picture={<Clip src="rise" push={0.12} />} />
);

const You: React.FC<SceneProps> = ({ track, sceneStart }) => (
  <Frame where="المركبة وجنبها إنجنيويتي" credit="NASA/JPL-Caltech/MSSS" picture={<Pan src="selfie" w={3807} ht={2800} from={{ x: 0.485, y: 0.4, h: 0.36 }} to={{ x: 0.6, y: 0.5, h: 0.97 }} />}>
    <Pop at={beat(track, "ابدأها", sceneStart)} from="up" style={{ position: "absolute", top: 1190, width: "100%", display: "flex", justifyContent: "center" }}>
      <div dir="rtl" style={{ width: 860, textAlign: "center", fontFamily: theme.font, fontWeight: 800, fontSize: 62, lineHeight: 1.45, color: theme.bg, background: theme.accent, padding: "10px 30px 26px", borderRadius: 34 }}>
        شو التجربة الصغيرة اللي رح تبلّش فيها؟
        <div dir="ltr" style={{ fontSize: 44, lineHeight: 1.5 }}>Leesh.tech</div>
      </div>
    </Pop>
  </Frame>
);

export const video: VideoDef = {
  id: "mars-helicopter",
  slug: "mars-helicopter",
  track: voice as VoiceTrack,
  effects: "sfx-voice.wav",
  keywords: ["AI", "عالمريخ", "كيلوين", "بالمية", "عكس", "الحقيقي", "خمسة", "وسبعين", "انكسرت", "صغيرة"],
  scenes: [
    { id: "takeoff", anchor: "هاد", component: Takeoff },
    { id: "name", anchor: "اسمها", component: Name },
    { id: "air", anchor: "طيب", component: Air },
    { id: "blades", anchor: "يعني", component: Blades },
    { id: "rotors", anchor: "فشو", component: Rotors },
    { id: "rpm", anchor: "ألفين", component: Rpm },
    { id: "hear", anchor: "وهاد", component: Hear },
    { id: "five", anchor: "ناسا", component: Five },
    { id: "seventy-two", anchor: "طارت", component: SeventyTwo },
    { id: "years", anchor: "وضلّت", component: Years },
    { id: "broken", anchor: "بآخر", component: Broken },
    { id: "small", anchor: "بس", component: Small },
    { id: "door", anchor: "فتحت", component: Door },
    { id: "you", anchor: "وإنت", component: You },
  ],
};
