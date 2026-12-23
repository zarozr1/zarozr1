import React from "react";
import { interpolate, useCurrentFrame } from "remotion";
import { Cutout, PaperLine, PaperScene, Sfx } from "../../../components/Paper";
import { Polaroid, Scissors } from "../../../components/PaperProps";
import { beat, type SceneProps } from "../../../lib/words";

const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;

export const Cut: React.FC<SceneProps> = ({ track, sceneStart }) => {
  const frame = useCurrentFrame();
  const at = beat(track, "صورة", sceneStart);
  const split = interpolate(frame - at, [0, 14], [0, 1], clamp);
  const half = (side: "left" | "right") => (
    <div
      style={{
        position: side === "left" ? "relative" : "absolute",
        inset: 0,
        clipPath: side === "left" ? "polygon(0 0, 54% 0, 46% 100%, 0 100%)" : "polygon(54% 0, 100% 0, 100% 100%, 46% 100%)",
        transform: `translateX(${(side === "left" ? -1 : 1) * split * 50}px) rotate(${(side === "left" ? -1 : 1) * split * 7}deg)`,
      }}
    >
      <Polaroid />
    </div>
  );
  return (
    <PaperScene exit="side">
      <Cutout x={540} y={1040} width={520} rotate={-3}>{half("left")}{half("right")}</Cutout>
      <Cutout at={5} x={540} y={interpolate(frame - at, [-8, 6], [1520, 1390], clamp)} width={230}>
        <Scissors open={interpolate(frame - at, [-14, -5, 3], [0.2, 1, 0], clamp)} />
      </Cutout>
      <PaperLine track={track} sceneStart={sceneStart} hero="صورة" heroSize={220} />
      <Sfx name="whoosh" /><Sfx name="snip" at={at} volume={0.8} />
    </PaperScene>
  );
};
