import React from "react";
import { AbsoluteFill, Img, spring, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import type { VideoDef } from "../../components/VoiceVideo";
import { toFrame, type VoiceTrack } from "../../lib/words";
import { Hosted, video as base } from "../ipad-mini/Video";

// The same reel, presented by a 3D character who speaks the recorded voice.
// Head: 512 px cut-outs at 30 fps (host/perf.py decides the acting, host/render.py draws it). Body: host/body.py.
type Pose = { s: number; chin: number; x: number; dim: number };
const TALK: Pose = { s: 0.93, chin: 1622, x: 540, dim: 0 };
const CLOSE: Pose = { s: 1.72, chin: 1590, x: 540, dim: 1 };
const LEAN: Pose = { s: 1.1, chin: 1690, x: 540, dim: 0 };
const INTRO: Pose = { s: 1.5, chin: 1640, x: 540, dim: 0 };
// [word, which one, offset in frames, pose]
const MOVES: [string, number, number, Pose][] = [
  ["شو", 0, -40, INTRO], ["شو", 0, -9, TALK],
  ["كامل", 0, -8, LEAN], ["وأنحف", 0, -6, TALK],
  ["وكمان", 0, -5, CLOSE], ["بيتحمّل", 0, -9, TALK],
  ["والسعر", 0, -5, CLOSE], ["ستمية", 0, -12, TALK],
  ["فولو", 0, -6, LEAN],
];

const Host: React.FC<{ track: VoiceTrack }> = ({ track }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const pose = MOVES.reduce<Pose>((p, [word, nth, off, to], i) => {
    const w = track.words.filter((x) => x.word.startsWith(word))[nth];
    if (!w) throw new Error(`host: no word "${word}"`);
    const k = i ? spring({ frame: frame - toFrame(w.start) - off, fps, config: { damping: 17, stiffness: 150, mass: 0.8 } }) : 1;
    return { s: p.s + (to.s - p.s) * k, chin: p.chin + (to.chin - p.chin) * k, x: p.x + (to.x - p.x) * k, dim: p.dim + (to.dim - p.dim) * k };
  }, TALK);
  const n = Math.min(966, Math.floor(frame / 2));
  const breath = Math.sin(frame / 34);
  return (
    <AbsoluteFill>
      <AbsoluteFill style={{ background: "radial-gradient(circle at 50% 62%, rgba(40,34,110,.92), rgba(4,4,14,.94) 62%)", opacity: Math.max(0, pose.dim) }} />
      <div style={{ position: "absolute", left: 0, top: 1060, width: 1080, height: 860, background: "linear-gradient(transparent, rgba(3,4,14,.72) 46%)", opacity: 0.9 }} />
      <div style={{ position: "absolute", left: pose.x - 254 * pose.s, top: pose.chin - 470 * pose.s, width: 512, height: 512, transformOrigin: "0 0", transform: `scale(${pose.s}) translateY(${breath * 1.6}px)` }}>
        <Img src={staticFile(`ipad-mini/host/${String(n).padStart(4, "0")}.webp`)} style={{ position: "absolute", left: 0, top: 0, width: 512, height: 512 }} />
        <Img src={staticFile("ipad-mini/host/body.webp")} style={{ position: "absolute", left: -106, top: 412, width: 720, transformOrigin: "50% 100%", transform: `scaleY(${1 + 0.004 * breath})` }} />
      </div>
    </AbsoluteFill>
  );
};

const inHost = (C: React.FC<any>): React.FC<any> => (p) => <Hosted.Provider value={true}><C {...p} /></Hosted.Provider>;

export const video: VideoDef = {
  ...base,
  id: "ipad-mini-host",
  host: Host,
  scenes: base.scenes.map((s) => ({ ...s, component: inHost(s.component) })),
};
