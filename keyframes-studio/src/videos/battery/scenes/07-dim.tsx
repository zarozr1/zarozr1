import React from "react";
import { interpolate, useCurrentFrame } from "remotion";
import { Cutout, PaperLine, PaperScene, Sfx } from "../../../components/Paper";
import { Slider } from "../../../components/PaperProps";
import { beat, type SceneProps } from "../../../lib/words";

const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;

export const Dim: React.FC<SceneProps> = ({ track, sceneStart }) => {
  const frame = useCurrentFrame();
  const down = beat(track, "وطّي", sceneStart);
  return (
    <PaperScene enter="flood" exit="side">
      <Cutout x={540} y={1210} width={300} rotate={-3}>
        <Slider value={interpolate(frame - down, [0, 34], [0.95, 0.2], clamp)} />
      </Cutout>
      <PaperLine track={track} sceneStart={sceneStart} hero="الإضاءة" heroSize={220} />
      <Sfx name="whoosh" volume={0.35} />
      {[0, 8, 16, 24, 32].map((f) => <Sfx key={f} name="tick" at={down + f} volume={0.3} />)}
      <Sfx name="hit" at={beat(track, "الإضاءة", sceneStart)} volume={0.35} />
    </PaperScene>
  );
};
