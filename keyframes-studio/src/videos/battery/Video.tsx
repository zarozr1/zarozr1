import type { VideoDef } from "../../components/VoiceVideo";
import type { VoiceTrack } from "../../lib/words";
import words from "./words.json";
import { Hook } from "./scenes/01-hook";

const track = words as VoiceTrack;

export const video: VideoDef = {
  id: "battery",
  slug: "battery",
  look: "paper",
  music: { file: "sfx/beat.wav", volume: 0.2 },
  track,
  scenes: [{ id: "hook", anchor: track.words[0]?.word ?? "", component: Hook }],
};
