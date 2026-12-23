import React from "react";
import { interpolate, useCurrentFrame } from "remotion";
import { Cutout, PaperLine, PaperScene, Sfx } from "../../../components/Paper";
import { Phone } from "../../../components/PaperProps";
import { beat, type SceneProps } from "../../../lib/words";

const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;

export const Screen: React.FC<SceneProps> = ({ track, sceneStart }) => {
  const frame = useCurrentFrame();
  const at = beat(track, "الشاشة", sceneStart);
  const big = beat(track, "كبيرة", sceneStart);
  const on = interpolate(frame - at, [-2, 6], [0, 1], clamp);
  const glow = on * (1 + 0.35 * interpolate(frame - big, [0, 14], [0, 1], clamp));
  return (
    <PaperScene enter="blinds">
      <svg width={1080} height={1920} style={{ position: "absolute" }}>
        {Array.from({ length: 16 }, (_, i) => (
          <path key={i} d={`M-26 -300 L0 ${-300 - 150 * glow} L26 -300Z`} fill="#58c322" opacity={on} transform={`translate(540 1290) rotate(${i * 22.5 + frame * 0.25})`} />
        ))}
      </svg>
      <Cutout x={540} y={1290} width={290} rotate={3}>
        <Phone><rect x={16} y={16} width={268} height={568} rx={34} fill="#1d1e15" opacity={1 - on} /></Phone>
      </Cutout>
      <PaperLine track={track} sceneStart={sceneStart} hero="الشاشة" heroSize={220} />
      <Sfx name="whoosh" volume={0.3} /><Sfx name="hit" at={at} volume={0.35} /><Sfx name="pop" at={big} volume={0.35} />
    </PaperScene>
  );
};
