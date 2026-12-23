import React from "react";
import { interpolate, useCurrentFrame } from "remotion";
import { Cutout, PaperLine, PaperScene, Sfx } from "../../../components/Paper";
import { PaperPlane } from "../../../components/PaperProps";
import { beat, type SceneProps } from "../../../lib/words";

const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;

export const Plane: React.FC<SceneProps> = ({ track, sceneStart }) => {
  const frame = useCurrentFrame();
  const at = beat(track, "وضع", sceneStart);
  const fly = interpolate(frame - at, [0, 50], [0, 1], { ...clamp, easing: (t) => t * t });
  return (
    <PaperScene enter="side">
      <svg width={1080} height={1920} style={{ position: "absolute" }}>
        <path d="M120 1560 Q420 1500 520 1240" fill="none" stroke="#37352a" strokeWidth={7} strokeDasharray="6 24" strokeLinecap="round" strokeDashoffset={frame * 1.5} />
      </svg>
      <Cutout x={540 + fly * 170} y={1200 - fly * 110} width={600 - fly * 70} rotate={-2 - fly * 8} from="left" sway={3}><PaperPlane /></Cutout>
      <PaperLine track={track} sceneStart={sceneStart} hero="وضع الطيران" heroSize={185} />
      <Sfx name="whoosh" volume={0.3} /><Sfx name="hit" at={at} volume={0.3} /><Sfx name="whoosh" at={at + 14} volume={0.35} />
    </PaperScene>
  );
};
