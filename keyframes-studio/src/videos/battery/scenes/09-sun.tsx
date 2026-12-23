import React from "react";
import { interpolate, useCurrentFrame } from "remotion";
import { Cutout, PaperLine, PaperScene, Sfx } from "../../../components/Paper";
import { Phone, Sun } from "../../../components/PaperProps";
import { beat, type SceneProps } from "../../../lib/words";

const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;

export const SunAway: React.FC<SceneProps> = ({ track, sceneStart }) => {
  const frame = useCurrentFrame();
  const at = beat(track, "الشمس", sceneStart);
  const away = interpolate(frame - at, [-14, 14], [0, 1], { ...clamp, easing: (t) => 1 - (1 - t) ** 3 });
  return (
    <PaperScene>
      <Cutout x={400} y={1130} width={560} from="scale" sway={0}><Sun spin={frame * 0.6} rays={0.8 + 0.2 * Math.sin(frame / 6)} /></Cutout>
      <Cutout x={560 + away * 230} y={1240 + away * 90} width={200} rotate={-6 + away * 24}><Phone /></Cutout>
      <PaperLine track={track} sceneStart={sceneStart} hero="الشمس" heroSize={230} heroDrop={80} />
      <Sfx name="whoosh" volume={0.3} /><Sfx name="hit" at={at} volume={0.35} />
    </PaperScene>
  );
};
