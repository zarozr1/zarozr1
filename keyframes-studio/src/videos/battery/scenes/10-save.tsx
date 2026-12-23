import React from "react";
import { interpolate, useCurrentFrame } from "remotion";
import { Cutout, Disc, PaperLine, PaperScene, Sfx, Sparkles } from "../../../components/Paper";
import { Battery, Bookmark } from "../../../components/PaperProps";
import { beat, type SceneProps } from "../../../lib/words";

const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;

export const Save: React.FC<SceneProps> = ({ track, sceneStart }) => {
  const frame = useCurrentFrame();
  const video = beat(track, "الفيديو", sceneStart);
  const before = beat(track, "قبل", sceneStart);
  return (
    <PaperScene exit="none">
      <Disc x={400} y={1220} r={240} />
      <Cutout x={400} y={1210} width={300} rotate={-2}><Battery level={interpolate(frame, [before, before + 70], [0.05, 1], clamp)} /></Cutout>
      <Cutout at={video} x={780} y={1160} width={230} rotate={7} from="right"><Bookmark /></Cutout>
      <Sparkles at={video + 10} points={[[930, 960, 40], [660, 1420, 30], [140, 960, 28]]} />
      <PaperLine track={track} sceneStart={sceneStart} hero="احفظ" heroSize={240} />
      <Sfx name="whoosh" volume={0.3} /><Sfx name="hit" volume={0.35} /><Sfx name="pop" at={video} volume={0.5} />
      {[0, 14, 28, 42, 56].map((f) => <Sfx key={f} name="tick" at={before + f} volume={0.25} />)}
    </PaperScene>
  );
};
