import React from "react";
import { interpolate, useCurrentFrame } from "remotion";
import { Cutout, Disc, PaperLine, PaperScene, Sfx } from "../../../components/Paper";
import { Battery, Thermometer } from "../../../components/PaperProps";
import { beat, type SceneProps } from "../../../lib/words";

const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;

export const Heat: React.FC<SceneProps> = ({ track, sceneStart }) => {
  const frame = useCurrentFrame();
  const at = beat(track, "خمسة", sceneStart);
  const hurt = beat(track, "بتأذي", sceneStart);
  const shake = frame > hurt ? Math.sin((frame - hurt) * 1.3) * 5 * interpolate(frame - hurt, [0, 45], [1, 0.15], clamp) : 0;
  return (
    <PaperScene exit="none">
      <Disc at={hurt} x={760} y={1230} r={190} />
      <Cutout x={370} y={1250} width={280} rotate={-4}><Thermometer level={interpolate(frame, [10, at + 20], [0.1, 1], clamp)} /></Cutout>
      <Cutout at={hurt} x={760} y={1230} width={210} rotate={8 + shake} from="right">
        <Battery level={interpolate(frame - hurt, [5, 70], [0.8, 0.1], clamp)} />
      </Cutout>
      <PaperLine track={track} sceneStart={sceneStart} hero="خمسة وثلاثين" heroSize={270} heroText="35°" />
      <Sfx name="whoosh" volume={0.3} /><Sfx name="hit" at={at} volume={0.35} /><Sfx name="hit" at={hurt} volume={0.35} />
    </PaperScene>
  );
};
