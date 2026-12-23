import React from "react";
import { interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { Cutout, Disc, PaperLine, PaperScene, Sfx, Sparkles } from "../../../components/Paper";
import { Hourglass } from "../../../components/PaperProps";
import { beat, type SceneProps } from "../../../lib/words";

export const Hours: React.FC<SceneProps> = ({ track, sceneStart }) => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const at = beat(track, "ثلاث", sceneStart);
  return (
    <PaperScene>
      <Disc x={540} y={1190} r={330} />
      <Cutout x={540} y={1180} width={470} rotate={4}>
        <Hourglass level={interpolate(frame, [0, durationInFrames], [0.1, 0.95])} />
      </Cutout>
      <Sparkles at={at} points={[[170, 860, 42], [910, 900, 30], [160, 1470, 26]]} />
      <PaperLine track={track} sceneStart={sceneStart} hero="ثلاث ساعات" heroSize={200} />
      <Sfx name="whoosh" /><Sfx name="hit" at={at} />
    </PaperScene>
  );
};
