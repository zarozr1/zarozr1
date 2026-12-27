// Arabic example. Copy this for Arabic videos; see keyframes/05-arabic.md.
import React from "react";
import { interpolate, useCurrentFrame } from "remotion";
import { Label, Pop, Scene } from "../../components/Motion";
import type { VideoDef } from "../../components/VoiceVideo";
import { theme } from "../../lib/theme";
import { beat, type SceneProps, type VoiceTrack } from "../../lib/words";
import { Finger, Grid, Pen, Phone, useSpring } from "../touchscreen/Video";
import words from "./words.json";

const track = words as VoiceTrack;
const CX = 540;
const CY = 1180;

const Hook: React.FC<SceneProps> = ({ track, sceneStart }) => {
  const frame = useCurrentFrame();
  const tap = beat(track, "لمسة", sceneStart);
  const pen = beat(track, "القلم", sceneStart);
  const fingerIn = useSpring(0);
  const press = useSpring(tap);
  const penIn = useSpring(pen - 2);
  const ripple = Math.max(0, frame - tap);
  return (
    <Scene>
      <Phone>
        <circle cx={CX} cy={CY} r={ripple * 9} fill="none" stroke={theme.accent} strokeWidth={6} strokeOpacity={Math.max(0, 1 - ripple / 35)} />
        <Finger x={CX} y={interpolate(fingerIn, [0, 1], [1700, 1260]) + press * 40 + penIn * 1600} />
        <Pen x={CX + (1 - penIn) * 1200} y={CY - (1 - penIn) * 60 + Math.sin(frame / 6) * 10 * penIn} />
      </Phone>
      {frame < pen ? <Label at={tap}>بتحس</Label> : <Label at={pen + 14} color={theme.danger}>بتتجاهله</Label>}
    </Scene>
  );
};

const Question: React.FC<SceneProps> = () => {
  const frame = useCurrentFrame();
  return (
    <Scene>
      <Pop at={0} style={{ position: "absolute", top: 640, width: "100%", textAlign: "center" }}>
        <div style={{ fontFamily: theme.font, fontWeight: 800, fontSize: 560, lineHeight: 1.4, color: theme.accent, transform: `rotate(${Math.sin(frame / 12) * 6}deg)` }}>
          ؟
        </div>
      </Pop>
    </Scene>
  );
};

const Wires: React.FC<SceneProps> = ({ track, sceneStart }) => {
  const frame = useCurrentFrame();
  const charged = beat(track, "شحنة", sceneStart);
  const glow = frame >= charged ? 0.5 + 0.5 * Math.sin((frame - charged) / 4) : 0;
  return (
    <Scene>
      <Phone>
        <Grid progress={interpolate(frame, [0, 60], [0, 1], { extrapolateRight: "clamp" })} glow={glow} />
      </Phone>
      <Label at={beat(track, "شبكة", sceneStart)}>شبكة أسلاك تحت الزجاج</Label>
    </Scene>
  );
};

const Pull: React.FC<SceneProps> = ({ track, sceneStart }) => {
  const frame = useCurrentFrame();
  const pulls = beat(track, "فبيسحب", sceneStart);
  const fingerIn = useSpring(0);
  return (
    <Scene>
      <Phone>
        <Grid progress={1} glow={0.6} />
        {Array.from({ length: 14 }, (_, i) => {
          const t = Math.max(0, frame - pulls - i * 3);
          const dist = Math.max(0, 260 - t * 6);
          const angle = (i / 14) * Math.PI * 2;
          return <circle key={i} cx={CX + Math.cos(angle) * dist} cy={CY + Math.sin(angle) * dist} r={10} fill={theme.highlight} opacity={t > 0 && dist > 0 ? 1 : 0} />;
        })}
        <Finger x={CX} y={CY + 60 + (1 - fingerIn) * 500} />
      </Phone>
      <Label at={pulls}>بيسحب الشحنة</Label>
    </Scene>
  );
};

const Locate: React.FC<SceneProps> = ({ track, sceneStart }) => {
  const frame = useCurrentFrame();
  const at = beat(track, "مكانك", sceneStart);
  const lock = useSpring(at);
  const x = interpolate(lock, [0, 1], [360, 598]);
  const y = interpolate(lock, [0, 1], [820, 1240]);
  return (
    <Scene>
      <Phone>
        <Grid progress={1} dip={{ x: 598, y: 1240, r: 40 + Math.sin(frame / 5) * 6 }} />
        <line x1={x} y1={700} x2={x} y2={1680} stroke={theme.text} strokeWidth={2} />
        <line x1={295} y1={y} x2={785} y2={y} stroke={theme.text} strokeWidth={2} />
      </Phone>
      <Label at={at}>هنا بالظبط</Label>
    </Scene>
  );
};

const PlasticPen: React.FC<SceneProps> = ({ track, sceneStart }) => {
  const frame = useCurrentFrame();
  return (
    <Scene>
      <Phone>
        <Grid progress={1} />
        <Pen x={CX} y={CY + 12 + Math.sin(frame / 6) * 14} />
      </Phone>
      <Pop at={beat(track, "فالشاشة", sceneStart)} style={{ position: "absolute", top: 860, width: "100%", textAlign: "center" }}>
        <span style={{ fontFamily: theme.font, fontWeight: 800, fontSize: 360, color: theme.danger }}>✕</span>
      </Pop>
      <Label at={beat(track, "البلاستيك", sceneStart)} color={theme.danger}>بلاستيك = مفيش توصيل</Label>
    </Scene>
  );
};

const Cta: React.FC<SceneProps> = () => {
  const frame = useCurrentFrame();
  return (
    <Scene>
      <Pop at={4} style={{ position: "absolute", top: 1000, width: "100%", display: "flex", justifyContent: "center" }}>
        <div dir="rtl" style={{ fontFamily: theme.font, fontWeight: 800, fontSize: 80, color: theme.text, background: theme.highlight, padding: "20px 120px", borderRadius: 28, transform: `scale(${1 + Math.sin(frame / 8) * 0.04})` }}>
          متابعة
        </div>
      </Pop>
    </Scene>
  );
};

export const video: VideoDef = {
  id: "touchscreen-ar",
  slug: "touchscreen-ar",
  track,
  keywords: ["صباعك", "القلم", "شبكة", "الشحنة", "البلاستيك", "تابعنا"],
  scenes: [
    { id: "hook", anchor: "شاشة", component: Hook },
    { id: "question", anchor: "ليه", component: Question },
    { id: "wires", anchor: "تحت", component: Wires },
    { id: "pull", anchor: "صباعك", component: Pull },
    { id: "locate", anchor: "والموبايل", component: Locate },
    { id: "pen", anchor: "لكن", component: PlasticPen },
    { id: "cta", anchor: "تابعنا", component: Cta },
  ],
};
