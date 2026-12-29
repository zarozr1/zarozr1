import React from "react";
import { Clip3D } from "../../components/Clip3D";
import { Badge } from "../../components/Objects";
import type { VideoDef } from "../../components/VoiceVideo";
import { theme } from "../../lib/theme";
import { beat, type SceneProps, type VoiceTrack } from "../../lib/words";
import rami from "./rami.json";
import shami from "./shami.json";

// Opening of the drone reel, rebuilt in Blender. Two voices to choose from.
const Hook: React.FC<SceneProps> = () => <Clip3D src="drone-3d/hook.mp4" />;
const Why: React.FC<SceneProps> = () => <Clip3D src="drone-3d/why.mp4" />;
const Lift: React.FC<SceneProps> = ({ track, sceneStart }) => (
  <>
    <Clip3D src="drone-3d/lift.mp4" />
    <Badge at={beat(track, "لفوق", sceneStart)} top={1400}>لفوق ↑</Badge>
  </>
);
const Torque: React.FC<SceneProps> = ({ track, sceneStart }) => (
  <>
    <Clip3D src="drone-3d/torque.mp4" />
    <Badge at={beat(track, "بالعكس", sceneStart)} top={1530} color={theme.highlight}>الجسم بالعكس</Badge>
  </>
);

const make = (id: string, track: VoiceTrack): VideoDef => ({
  id,
  slug: "drone-3d",
  track,
  effects: `sfx-${id.replace("drone-3d-", "")}.wav`,
  keywords: ["الأربعة", "البلبل", "لفوق", "بالعكس"],
  scenes: [
    { id: "hook", anchor: "لو", component: Hook },
    { id: "why", anchor: "طيب", component: Why },
    { id: "lift", anchor: "كل", component: Lift },
    { id: "torque", anchor: "بس", component: Torque },
  ],
});

export const videoShami = make("drone-3d-shami", shami as VoiceTrack);
export const videoRami = make("drone-3d-rami", rami as VoiceTrack);
