import React from "react";
import { interpolate, useCurrentFrame } from "remotion";
import { Cutout, PaperLine, PaperScene, Sfx } from "../../../components/Paper";
import { Phone } from "../../../components/PaperProps";
import { beat, type SceneProps } from "../../../lib/words";

const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;

export const Hook: React.FC<SceneProps> = ({ track, sceneStart }) => {
  const frame = useCurrentFrame();
  const at = beat(track, "نايم", sceneStart);
  // The charge visibly falls from frame 0; the phone "falls asleep" on the hero word.
  const level = interpolate(frame, [0, 150], [0.92, 0.12], clamp);
  const tilt = interpolate(frame - at, [0, 16], [0, 9], clamp);
  return (
    <PaperScene enter="none">
      <Cutout x={540} y={1230} width={400} rotate={-3 + tilt}>
        <Phone>
          <rect x={16} y={16} width={268} height={568} rx={34} fill="#1d1e15" />
          <rect x={110} y={30} width={80} height={20} rx={10} fill="#000" />
          <rect x={85} y={215} width={130} height={210} rx={22} fill="none" stroke="#d8d2b0" strokeWidth={9} />
          <rect x={125} y={196} width={50} height={16} rx={6} fill="#d8d2b0" />
          <rect x={98} y={228 + 184 * (1 - level)} width={104} height={184 * level} rx={10} fill="#58c322" />
        </Phone>
      </Cutout>
      {[0, 1, 2].map((i) => {
        const f = frame - at - i * 12;
        if (f < 0) return null;
        const k = (f % 60) / 60;
        return (
          <div key={i} style={{ position: "absolute", left: 770 + i * 45 + Math.sin(f / 9) * 10, top: 930 - i * 60 - k * 60, fontFamily: "'Playfair Display', serif", fontStyle: "italic", fontWeight: 700, fontSize: 80 + i * 26, color: "#37352a", opacity: interpolate(k, [0, 0.15, 0.8, 1], [0, 1, 1, 0]) }}>z</div>
        );
      })}
      <PaperLine track={track} sceneStart={sceneStart} hero="نايم" heroSize={205} />
      <Sfx name="pop" /><Sfx name="hit" at={at} volume={0.35} />
    </PaperScene>
  );
};
