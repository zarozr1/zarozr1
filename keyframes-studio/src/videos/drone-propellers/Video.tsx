import React from "react";
import { Pop, Scene } from "../../components/Motion";
import type { VideoDef } from "../../components/VoiceVideo";
import { theme } from "../../lib/theme";
import { beat, type SceneProps, type VoiceTrack } from "../../lib/words";
import words from "./words.json";

const track = words as VoiceTrack;

const Hook: React.FC<SceneProps> = ({ track, sceneStart }) => (
  <Scene>
    <Pop at={0} style={{ position: "absolute", top: 900, width: "100%", textAlign: "center" }}>
      <div style={{ fontFamily: theme.font, fontWeight: 800, fontSize: 160, color: theme.accent }}>
        {track.words[0]?.word}
      </div>
    </Pop>
  </Scene>
);

export const video: VideoDef = {
  id: "drone-propellers",
  slug: "drone-propellers",
  track,
  keywords: [],
  scenes: [{ id: "hook", anchor: track.words[0]?.word ?? "", component: Hook }],
};
