import React from "react";
import { useCurrentFrame } from "remotion";
import { Cutout, PaperLine, PaperScene, Sfx, Sparkles } from "../../../components/Paper";
import { Stopwatch } from "../../../components/PaperProps";
import { beat, type SceneProps } from "../../../lib/words";

export const Time: React.FC<SceneProps> = ({ track, sceneStart }) => {
  const frame = useCurrentFrame();
  const at = beat(track, "كلمة", sceneStart);
  // The hand jumps in steps, one per tick sound.
  const step = Math.floor(frame / 12) + Math.min(1, (frame % 12) / 3);
  return (
    <PaperScene enter="blinds" exit="side">
      <Cutout x={540} y={1160} width={600} from="top" rotate={-4} sway={3}><Stopwatch turns={step / 12} /></Cutout>
      <Sparkles at={at} points={[[150, 900, 40], [930, 1420, 30]]} />
      <PaperLine track={track} sceneStart={sceneStart} hero="كلمة" heroSize={220} />
      <Sfx name="whoosh" />
      {[1, 2, 3, 4, 5, 6].map((i) => <Sfx key={i} name="tick" at={i * 12} volume={0.35} />)}
      <Sfx name="hit" at={at} />
    </PaperScene>
  );
};
