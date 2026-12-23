import React from "react";
import { interpolate, useCurrentFrame } from "remotion";
import { Cutout, Disc, PaperLine, PaperScene, Sfx } from "../../../components/Paper";
import { Laptop } from "../../../components/PaperProps";
import { paper } from "../../../lib/theme";
import { beat, type SceneProps } from "../../../lib/words";

// A timeline that fills itself, clip by clip.
export const Claude: React.FC<SceneProps> = ({ track, sceneStart }) => {
  const frame = useCurrentFrame();
  const colors = [paper.accent, paper.light, paper.mid, "#3b9a16"];
  const clips = Array.from({ length: 28 }, (_, i) => {
    const row = i % 4;
    const k = interpolate(frame - 10 - i * 2, [0, 6], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
    return <rect key={i} x={135 + Math.floor(i / 4) * 90} y={200 + row * 60} width={80 * k} height={44} rx={8} fill={colors[(i + row) % 4]} />;
  });
  const head = interpolate(frame, [10, 70], [135, 765], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  return (
    <PaperScene enter="flood" exit="none">
      <Disc at={4} x={540} y={1180} r={350} />
      <Cutout at={4} x={540} y={1200} width={840} sway={1}>
        <Laptop>
          <rect x={135} y={50} width={630} height={120} rx={12} fill="#2b2d1f" />
          <rect x={135} y={50} width={head - 135} height={120} rx={12} fill={paper.accentDark} />
          {clips}
          <rect x={head} y={40} width={6} height={410} fill="#fff" />
        </Laptop>
      </Cutout>
      <PaperLine track={track} sceneStart={sceneStart} hero="كلود" heroSize={250} />
      <Sfx name="whoosh" /><Sfx name="hit" at={beat(track, "كلود", sceneStart)} />
      {[14, 24, 34, 44, 54].map((f) => <Sfx key={f} name="pop" at={f} volume={0.25} />)}
    </PaperScene>
  );
};
