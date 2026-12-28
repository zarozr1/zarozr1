import React from "react";
import { interpolate, useCurrentFrame } from "remotion";
import { Label, Scene, useSpring } from "../../components/Motion";
import { Badge, BigQuestion, Canvas, Photo, Propeller, SideDrone, SignOff, TopDrone } from "../../components/Objects";
import type { VideoDef } from "../../components/VoiceVideo";
import { theme } from "../../lib/theme";
import { beat, type SceneProps, type VoiceTrack } from "../../lib/words";
import words from "./words.json";

const track = words as VoiceTrack;
const CW = theme.accent;
const CCW = theme.highlight;
const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;

// All four spin clockwise, so the body is pushed counter-clockwise.
const Hook: React.FC<SceneProps> = ({ track, sceneStart }) => {
  const frame = useCurrentFrame();
  const out = beat(track, "يلف", sceneStart);
  const t = Math.max(0, frame - out);
  const wobble = interpolate(frame, [beat(track, "الاتجاه", sceneStart), out], [0, 1], clamp);
  const a = frame * 23;
  const draw = beat(track, "لفوا", sceneStart);
  if (frame < draw) {
    return (
      <Scene>
        <Photo src="photos/quadcopter.jpg" credit="Josh Sorenson / CC0" at={-30} height={900} position="48% 50%" zoom={0.9} />
      </Scene>
    );
  }
  return (
    <Scene>
      <Canvas>
        <TopDrone y={1060} scale={1.05} angles={[a, a + 40, a + 80, a + 120]} dirs={[1, 1, 1, 1]} colors={[CW, CW, CW, CW]}
          body={Math.sin(frame / 5) * 5 * wobble - Math.min(t * t * 0.09, t * 9)} />
      </Canvas>
    </Scene>
  );
};

const Lift: React.FC<SceneProps> = ({ track, sceneStart }) => {
  const frame = useCurrentFrame();
  const down = beat(track, "بتدفع", sceneStart);
  const up = beat(track, "فبترفع", sceneStart);
  const rise = useSpring(up);
  if (frame >= up) {
    return (
      <Scene>
        <Photo src="photos/quadcopter.jpg" credit="Josh Sorenson / CC0" at={up} />
        <Badge at={beat(track, "لفوق", sceneStart)} top={1500}>لفوق ↑</Badge>
      </Scene>
    );
  }
  return (
    <Scene>
      <Canvas>
        <SideDrone x={540} y={900 - rise * 100 + Math.sin(frame / 8) * 10} scale={1.08} />
        {[-270, 270].flatMap((x) => [0, 1, 2].map((i) => {
          const p = ((frame - down) / 34 + i / 3) % 1;
          return frame < down ? null : (
            <path key={`${x}${i}`} transform={`translate(${540 + x} ${1010 + p * 380})`} d="M -34 -20 L 0 20 L 34 -20" fill="none" stroke={CCW} strokeWidth={16} strokeLinecap="round" strokeLinejoin="round" opacity={Math.sin(p * Math.PI)} />
          );
        }))}
      </Canvas>
      <Label at={beat(track, "الهوا", sceneStart)} color={CCW}>هوا لتحت</Label>
    </Scene>
  );
};

const Torque: React.FC<SceneProps> = ({ track, sceneStart }) => {
  const frame = useCurrentFrame();
  const push = beat(track, "بتدفع", sceneStart);
  const t = Math.max(0, frame - push);
  return (
    <Scene>
      <Canvas>
        <g transform={`translate(540 1050) rotate(${-t * 2.4})`}>
          <rect x={-310} y={-46} width={620} height={92} rx={46} fill="#5a6684" />
          <circle cx={-250} r={24} fill={CCW} />
          <circle cx={250} r={24} fill={CCW} />
        </g>
        <g transform="translate(540 1050)">
          <Propeller angle={frame * 23} r={210} color={CW} dir={1} />
          {t > 0 ? (
            <g fill="none" stroke={CCW} strokeWidth={14} strokeLinecap="round" strokeLinejoin="round" transform={`rotate(${-t * 0.6})`}>
              <path d="M 330 190 A 380 380 0 0 1 -330 190" />
              <path d="M 330 190 m -44 14 l 44 -14 l 12 46" />
            </g>
          ) : null}
        </g>
      </Canvas>
      <Badge at={beat(track, "بالعكس", sceneStart)} top={1500} color={CCW}>الجسم بالعكس</Badge>
    </Scene>
  );
};

const Heli: React.FC<SceneProps> = ({ track, sceneStart }) => {
  const frame = useCurrentFrame();
  const tail = beat(track, "بمروحة", sceneStart);
  const blade = Math.abs(Math.cos(frame * 0.7)) * 300 + 80;
  if (frame >= tail) {
    return (
      <Scene>
        <Photo src="photos/tail-rotor.jpg" credit="Jonathan Cutrer / CC BY 2.0" at={tail} position="60% 50%" />
        <Badge at={beat(track, "الذيل", sceneStart)} top={1500}>مروحة الذيل</Badge>
      </Scene>
    );
  }
  return (
    <Scene>
      <Canvas>
        <g transform={`translate(${interpolate(frame, [0, 30], [700, 460], clamp)} ${1050 + Math.sin(frame / 7) * 14})`}>
          <path d="M 120 -30 L 470 -70 L 480 -34 L 120 60 Z" fill="#8e9ab8" />
          <path d="M 440 -60 L 500 -150 L 520 -40 Z" fill="#8e9ab8" />
          <ellipse rx={210} ry={130} fill="#c9d2e6" />
          <path d="M -200 -20 Q -150 -115 -20 -112 L -20 0 Z" fill="#0e1422" />
          <rect x={-14} y={-190} width={28} height={80} fill="#5a6684" />
          <ellipse cy={-196} rx={400} ry={16} fill={CW} fillOpacity={0.2} />
          <ellipse cy={-196} rx={blade} ry={8} fill={CW} />
          <path d="M -90 125 V 180 M 90 125 V 180 M -190 182 H 190" stroke="#8e9ab8" strokeWidth={16} strokeLinecap="round" />
          <g transform="translate(500 -100) scale(0.5)"><Propeller angle={frame * 25} color={CCW} arrow={false} glow={1} /></g>
        </g>
      </Canvas>
      <Label at={6}>هليكوبتر</Label>
    </Scene>
  );
};

const Pairs: React.FC<SceneProps> = ({ track, sceneStart }) => {
  const frame = useCurrentFrame();
  const right = beat(track, "مروحتين", sceneStart);
  const left = beat(track, "ومروحتين", sceneStart);
  const lock = beat(track, "كل", sceneStart);
  const c1 = frame >= right ? CW : "#8792ad";
  const c2 = frame >= left ? CCW : "#8792ad";
  const g1 = frame >= right ? 0.6 + 0.4 * Math.sin(frame / 6) : 0;
  const g2 = frame >= left ? 0.6 + 0.4 * Math.cos(frame / 6) : 0;
  const a = frame * 23;
  return (
    <Scene>
      <Canvas>
        <TopDrone angles={[a, -a, a + 50, -a - 50]} colors={[c1, c2, c1, c2]} glow={[g1, g2, g1, g2]}
          body={Math.sin(frame / 14) * 9 * (1 - interpolate(frame, [lock, lock + 40], [0, 1], clamp))} />
      </Canvas>
      {frame < lock ? (
        <>
          <Badge at={beat(track, "يمين", sceneStart)} top={1500} left={540} width={420} size={58} color={CW}>2 يمين</Badge>
          <Badge at={beat(track, "شمال", sceneStart)} top={1500} left={120} width={420} size={58} color={CCW}>2 شمال</Badge>
        </>
      ) : (
        <Badge at={beat(track, "ثابت", sceneStart)} top={1500} color={theme.text}>ثابت</Badge>
      )}
    </Scene>
  );
};

const Forward: React.FC<SceneProps> = ({ track, sceneStart }) => {
  const frame = useCurrentFrame();
  const rear = beat(track, "المروحتين", sceneStart);
  const tiltAt = beat(track, "فبيميل", sceneStart);
  const goAt = beat(track, "وبيمشي", sceneStart);
  const tilt = useSpring(tiltAt);
  const go = Math.max(0, frame - goAt);
  return (
    <Scene>
      <Canvas>
        {Array.from({ length: 9 }, (_, i) => {
          const speed = 2 + (i % 3) * 2;
          const x = ((i * 173 + frame * speed + go * 24) % 1300) - 120;
          return <line key={i} x1={x} x2={x + 90 + go * 2} y1={650 + i * 92} y2={650 + i * 92} stroke={CCW} strokeOpacity={0.35} strokeWidth={6} strokeLinecap="round" />;
        })}
        <SideDrone x={540 - Math.min(60, go * 2)} y={1040 + Math.sin(frame / 8) * 10} scale={1.08} tilt={-tilt * 17} rear={frame >= rear ? 1 : 0} />
      </Canvas>
      <Label at={rear}>اللي ورا أسرع</Label>
    </Scene>
  );
};

const Turn: React.FC<SceneProps> = ({ track, sceneStart }) => {
  const frame = useCurrentFrame();
  const fast = beat(track, "بيسرع", sceneStart);
  const slow = beat(track, "وبيبطئ", sceneStart);
  const turn = beat(track, "فبيختل", sceneStart);
  const a = frame * 18 + Math.max(0, frame - fast) * 14;
  const b = frame * 18 - Math.max(0, frame - slow) * 12;
  const t = Math.max(0, frame - turn);
  return (
    <Scene>
      <Canvas>
        <TopDrone angles={[a, -b, a + 50, -b - 50]} colors={[CW, CCW, CW, CCW]}
          glow={[frame >= fast ? 1 : 0, 0, frame >= fast ? 1 : 0, 0]}
          body={Math.sin(frame / 12) * 2 - Math.min(t * 1.6, t * t * 0.05)} />
      </Canvas>
      <Badge at={fast} top={1500} left={540} width={420} size={58} color={CW}>أسرع</Badge>
      <Badge at={slow} top={1500} left={120} width={420} size={58} color={CCW}>أبطأ</Badge>
    </Scene>
  );
};

const Payoff: React.FC<SceneProps> = ({ track, sceneStart }) => {
  const frame = useCurrentFrame();
  const photo = beat(track, "بلا", sceneStart);
  const a = frame * 23;
  if (frame >= photo) {
    return (
      <Scene>
        <Photo src="photos/hills.jpg" credit="Jason Blackeye / CC0" at={photo} height={800} />
        <Badge at={beat(track, "دفة", sceneStart)} top={1450} left={540} width={410} size={54} color={theme.danger}>دفّة ✕</Badge>
        <Badge at={beat(track, "ذيل", sceneStart)} top={1450} left={130} width={410} size={54} color={theme.danger}>ذيل ✕</Badge>
      </Scene>
    );
  }
  return (
    <Scene>
      <Canvas>
        <TopDrone angles={[a, -a, a + 50, -a - 50]} colors={[CW, CCW, CW, CCW]} body={Math.sin(frame / 22) * 75} />
      </Canvas>
    </Scene>
  );
};

export const video: VideoDef = {
  id: "drone-propellers",
  slug: "drone-propellers",
  track,
  transitionSound: "sfx/whoosh.mp3",
  keywords: ["الأربعة", "البلبل", "بالعكس", "الذيل", "يمين", "شمال", "ثابت", "التوازن"],
  scenes: [
    { id: "hook", anchor: "لو", component: Hook },
    { id: "why", anchor: "ليش", component: BigQuestion },
    { id: "lift", anchor: "كل", component: Lift },
    { id: "torque", anchor: "بس", component: Torque },
    { id: "heli", anchor: "الهليكوبتر", component: Heli },
    { id: "pairs", anchor: "الدرون", component: Pairs },
    { id: "forward", anchor: "بدك", component: Forward },
    { id: "turn", anchor: "وبدك", component: Turn },
    { id: "payoff", anchor: "يعني", component: Payoff },
    { id: "cta", anchor: "تابع", component: SignOff },
  ],
};
