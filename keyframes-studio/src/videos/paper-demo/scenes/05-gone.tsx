import React from "react";
import { interpolate, useCurrentFrame } from "remotion";
import { Cutout, PaperLine, PaperScene, Sfx } from "../../../components/Paper";
import { Television } from "../../../components/PaperProps";
import { beat, type SceneProps } from "../../../lib/words";

export const Gone: React.FC<SceneProps> = ({ track, sceneStart }) => {
  const frame = useCurrentFrame();
  const at = beat(track, "راح", sceneStart);
  const on = interpolate(frame - at, [0, 9], [1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  return (
    <PaperScene enter="side" exit="none">
      <Cutout x={540} y={1160} width={760} rotate={-2}><Television on={on} /></Cutout>
      <PaperLine track={track} sceneStart={sceneStart} hero="راح" heroSize={260} />
      <Sfx name="whoosh" /><Sfx name="hit" at={at} volume={0.8} />
    </PaperScene>
  );
};
