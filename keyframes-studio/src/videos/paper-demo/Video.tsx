// Demo of the paper-collage look in Arabic. One file per scene, so several
// agents can build scenes at the same time without touching each other's work.
import type { VideoDef } from "../../components/VoiceVideo";
import type { VoiceTrack } from "../../lib/words";
import words from "./words.json";
import { Hook } from "./scenes/01-hook";
import { Hours } from "./scenes/02-hours";
import { Cut } from "./scenes/03-cut";
import { Time } from "./scenes/04-time";
import { Gone } from "./scenes/05-gone";
import { Claude } from "./scenes/06-claude";

export const video: VideoDef = {
  id: "paper-demo",
  slug: "paper-demo",
  look: "paper",
  music: { file: "sfx/beat.wav", volume: 0.4 },
  track: words as VoiceTrack,
  scenes: [
    { id: "hook", anchor: "كل", component: Hook },
    { id: "hours", anchor: "بس", component: Hours },
    { id: "cut", anchor: "بتقص", component: Cut },
    { id: "time", anchor: "بتوقّت", component: Time },
    { id: "gone", anchor: "ولما", component: Gone },
    { id: "claude", anchor: "خلّي", component: Claude },
  ],
};
