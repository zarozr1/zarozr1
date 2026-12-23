import React from "react";
import { interpolate, useCurrentFrame } from "remotion";
import { Cutout, PaperLine, PaperScene, Sfx } from "../../../components/Paper";
import { Battery, SignalBars } from "../../../components/PaperProps";
import { beat, type SceneProps } from "../../../lib/words";

const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;

export const Signal: React.FC<SceneProps> = ({ track, sceneStart }) => {
  const frame = useCurrentFrame();
  const weak = beat(track, "تضعف", sceneStart);
  const at = beat(track, "أكثر", sceneStart);
  const bars = interpolate(frame - weak, [0, 50], [4, 1], clamp);
  return (
    <PaperScene exit="side">
      <Cutout x={400} y={1210} width={500} rotate={-3}><SignalBars bars={bars} /></Cutout>
      <Cutout at={weak} x={810} y={1190} width={230} rotate={6} from="right">
        <Battery level={interpolate(frame, [weak + 10, at, at + 24], [0.9, 0.6, 0.08], clamp)} />
      </Cutout>
      <PaperLine track={track} sceneStart={sceneStart} hero="أكثر" heroSize={240} />
      <Sfx name="whoosh" volume={0.3} /><Sfx name="pop" at={weak} volume={0.3} /><Sfx name="hit" at={at} volume={0.4} />
    </PaperScene>
  );
};
