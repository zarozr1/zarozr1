import React from "react";
import { Burst, Shot, Sticker } from "../../components/Comic";
import type { VideoDef } from "../../components/VoiceVideo";
import { beat, type SceneProps, type VoiceTrack } from "../../lib/words";
import voice from "./voice.json";

const clip = (s: string) => `charger-brick/${s}.mp4`;
const plain = (s: string): React.FC<SceneProps> => () => <Shot src={clip(s)} />;

const Hook: React.FC<SceneProps> = ({ track, sceneStart }) => (
  <Shot src={clip("hook")}>
    <Burst at={beat(track, "طوبة", sceneStart) + 6} x={820} y={1080}>طَخ!</Burst>
  </Shot>
);

const Compare: React.FC<SceneProps> = ({ track, sceneStart }) => (
  <Shot src={clip("compare")}>
    <Sticker at={beat(track, "مية", sceneStart)} x={245} y={1335} size={84} color="#ffffff">140 واط</Sticker>
    <Sticker at={beat(track, "تلتمية", sceneStart)} x={725} y={1335} size={100} tilt={3}>380 واط</Sticker>
  </Shot>
);

const Gpu: React.FC<SceneProps> = ({ track, sceneStart }) => (
  <Shot src={clip("gpu")}>
    <Sticker at={beat(track, "مية", sceneStart)} x={400} y={1330} size={104}>175 واط</Sticker>
  </Shot>
);

const End: React.FC<SceneProps> = ({ track, sceneStart }) => (
  <Shot src={clip("end")}>
    <Sticker at={beat(track, "شاحن", sceneStart)} x={540} y={420} size={78} tilt={-2}>جاوبنا بالتعليقات</Sticker>
  </Shot>
);

export const video: VideoDef = {
  id: "charger-brick",
  slug: "charger-brick",
  track: voice as VoiceTrack,
  effects: "sfx-voice.wav",
  comic: { inside: "up", hot: "up", full: "up", unplug: "up" },
  keywords: ["الصغير", "طوبة", "نفتحها", "كهربا", "تنزّلها", "وتنعّمها", "الفرق", "تلتمية", "وتمانين", "أكبر", "وحرارة", "بالمية", "ليش", "كله", "كرت", "الشاشة", "بتلحّق", "تقطّع", "القوة", "عالآخر"],
  scenes: [
    { id: "hook", anchor: "ليش", component: Hook },
    { id: "open", anchor: "تعال", component: plain("open") },
    { id: "inside", anchor: "كهربا", component: plain("inside") },
    { id: "compare", anchor: "بس", component: Compare },
    { id: "hot", anchor: "يعني", component: plain("hot") },
    { id: "full", anchor: "طيب", component: plain("full") },
    { id: "gpu", anchor: "كرت", component: Gpu },
    { id: "unplug", anchor: "شيله", component: plain("unplug") },
    { id: "end", anchor: "يعني", component: End },
  ],
};
