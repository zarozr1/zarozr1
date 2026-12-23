// Voice: ElevenLabs "Laloosh" (eleven_v4), sped up 1.15x; words.json holds its exact timings.
import type { VideoDef } from "../../components/VoiceVideo";
import type { VoiceTrack } from "../../lib/words";
import words from "./words.json";
import { Hook } from "./scenes/01-hook";
import { Study } from "./scenes/02-study";
import { Network } from "./scenes/03-network";
import { Signal } from "./scenes/04-signal";
import { Screen } from "./scenes/05-screen";
import { Heat } from "./scenes/06-heat";
import { Dim } from "./scenes/07-dim";
import { Plane } from "./scenes/08-plane";
import { SunAway } from "./scenes/09-sun";
import { Save } from "./scenes/10-save";

export const video: VideoDef = {
  id: "battery",
  slug: "battery",
  look: "paper",
  music: { file: "sfx/beat.wav", volume: 0.12 },
  track: words as VoiceTrack,
  scenes: [
    { id: "hook", anchor: "بطاريتك", component: Hook },
    { id: "study", anchor: "دراسة", component: Study },
    { id: "network", anchor: "لأنه", component: Network },
    { id: "signal", anchor: "ولما", component: Signal },
    { id: "screen", anchor: "ولما", component: Screen },
    { id: "heat", anchor: "والحرارة", component: Heat },
    { id: "dim", anchor: "شو", component: Dim },
    { id: "plane", anchor: "ما", component: Plane },
    { id: "sun", anchor: "وابعده", component: SunAway },
    { id: "save", anchor: "احفظ", component: Save },
  ],
};
