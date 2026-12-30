import React from "react";
import { Burst, Shot, Sticker } from "../../components/Comic";
import type { VideoDef } from "../../components/VoiceVideo";
import { beat, type SceneProps, type VoiceTrack } from "../../lib/words";
import voice from "./voice.json";

const clip = (s: string) => `power-bank/${s}.mp4`;
const plain = (s: string): React.FC<SceneProps> => () => <Shot src={clip(s)} />;
const GREEN = "#5be38f";
const RED = "#ff6a5c";

const Hook: React.FC<SceneProps> = ({ track, sceneStart }) => (
  <Shot src={clip("hook")}>
    <Sticker at={beat(track, "مسموح", sceneStart)} until={beat(track, "ممنوع", sceneStart) - 6} x={540} y={330} size={104} color={GREEN}>مسموح ✓</Sticker>
    <Sticker at={beat(track, "ممنوع", sceneStart)} x={540} y={330} size={110} color={RED} tilt={3}>ممنوع ✕</Sticker>
  </Shot>
);

const Chain: React.FC<SceneProps> = ({ track, sceneStart }) => (
  <Shot src={clip("chain")}>
    <Burst at={beat(track, "بتولّع", sceneStart)} x={790} y={1180}>فشش!</Burst>
  </Shot>
);

const Rule: React.FC<SceneProps> = ({ track, sceneStart }) => (
  <Shot src={clip("rule")}>
    <Sticker at={beat(track, "اتنين", sceneStart)} until={beat(track, "مية", sceneStart) - 4} x={540} y={1290} size={92} color="#ffffff">2 لكل مسافر</Sticker>
    <Sticker at={beat(track, "مية", sceneStart)} x={540} y={1290} size={112} tilt={3}>100 Wh</Sticker>
  </Shot>
);

const Mah: React.FC<SceneProps> = ({ track, sceneStart }) => (
  <Shot src={clip("mah")}>
    <Sticker at={beat(track, "مسموح", sceneStart)} x={540} y={1300} size={104} color={GREEN}>≈ 74 Wh ✓</Sticker>
  </Shot>
);

const End: React.FC<SceneProps> = ({ track, sceneStart }) => (
  <Shot src={clip("end")}>
    <Sticker at={beat(track, "وإنت", sceneStart)} x={540} y={330} size={78} tilt={-2}>جاوبنا بالتعليقات</Sticker>
  </Shot>
);

export const video: VideoDef = {
  id: "power-bank",
  slug: "power-bank",
  track: voice as VoiceTrack,
  effects: "sfx-voice.wav",
  comic: { hook: 1540, bad: "up", up: "up" },
  keywords: ["مسموح", "ممنوع", "نفتحه", "ليثيوم", "طاقة", "انضغطت", "تماس", "بتسخن", "بتولّع", "فوق", "بيطفّيها", "بالمي", "تحت", "حدا", "السلسلة", "اتنين", "مية", "عشرين", "الفتحات", "تشحنه", "لحاله"],
  scenes: [
    { id: "hook", anchor: "الباور", component: Hook },
    { id: "open", anchor: "تعال", component: plain("open") },
    { id: "inside", anchor: "جوّاته", component: plain("inside") },
    { id: "bad", anchor: "إذا", component: plain("bad") },
    { id: "chain", anchor: "وأول", component: Chain },
    { id: "up", anchor: "فوق", component: plain("up") },
    { id: "down", anchor: "بس", component: plain("down") },
    { id: "rule", anchor: "لهيك", component: Rule },
    { id: "mah", anchor: "يعني", component: Mah },
    { id: "cover", anchor: "بس", component: plain("cover") },
    { id: "end", anchor: "يعني", component: End },
  ],
};
