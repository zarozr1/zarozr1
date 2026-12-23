import React from "react";
import { interpolate, useCurrentFrame } from "remotion";
import { Cutout, PaperLine, PaperScene, Sfx, Sparkles } from "../../../components/Paper";
import { Battery } from "../../../components/PaperProps";
import { beat, type SceneProps } from "../../../lib/words";

const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;

export const Study: React.FC<SceneProps> = ({ track, sceneStart }) => {
  const frame = useCurrentFrame();
  const at = beat(track, "خمسة", sceneStart);
  const off = beat(track, "مطفية", sceneStart);
  const level = interpolate(frame - at, [0, 45], [1, 0.55], clamp);
  return (
    <PaperScene exit="side">
      <Cutout x={540} y={1250} width={360} rotate={4}><Battery level={level} /></Cutout>
      <Sparkles at={at + 40} points={[[220, 960, 42], [860, 1080, 32], [240, 1440, 26]]} />
      {/* "screen off": the page itself goes dark for a moment */}
      <div style={{ position: "absolute", inset: -200, background: "#14150d", opacity: interpolate(frame - off, [0, 5, 16, 26], [0, 0.72, 0.72, 0], clamp) }} />
      <PaperLine track={track} sceneStart={sceneStart} hero="خمسة وأربعين بالمية" heroSize={270} heroText="45%" />
      <Sfx name="whoosh" volume={0.3} /><Sfx name="hit" at={at} volume={0.4} /><Sfx name="snip" at={off} volume={0.3} />
    </PaperScene>
  );
};
