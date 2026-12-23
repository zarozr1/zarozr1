import React from "react";
import { interpolate, useCurrentFrame } from "remotion";
import { Cutout, PaperLine, PaperScene, Sfx } from "../../../components/Paper";
import { Tower } from "../../../components/PaperProps";
import { beat, type SceneProps } from "../../../lib/words";

const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;

export const Network: React.FC<SceneProps> = ({ track, sceneStart }) => {
  const frame = useCurrentFrame();
  const at = beat(track, "الشبكة", sceneStart);
  return (
    <PaperScene enter="side">
      <Cutout x={540} y={1190} width={620} sway={0.8}><Tower wave={frame / 50} /></Cutout>
      <PaperLine track={track} sceneStart={sceneStart} hero="الشبكة" heroSize={230} />
      <Sfx name="whoosh" volume={0.3} /><Sfx name="hit" at={at} volume={0.35} />
      {[20, 45, 70, 95].map((f) => <Sfx key={f} name="tick" at={f} volume={0.2} />)}
    </PaperScene>
  );
};
