import React from "react";
import { interpolate, useCurrentFrame } from "remotion";
import { Label, Pop, Scene, useSpring } from "../../components/Motion";
import { Badge, Canvas, Photo, SideDrone, SignOff, TopDrone } from "../../components/Objects";
import type { VideoDef } from "../../components/VoiceVideo";
import { theme } from "../../lib/theme";
import { beat, type SceneProps, type VoiceTrack } from "../../lib/words";
import words from "./words.json";

const track = words as VoiceTrack;
const GOLD = theme.accent;
const BLUE = theme.highlight;

// The flight controller: the small part the story is about.
const Controller: React.FC<{ x: number; y: number; scale?: number; tilt?: number }> = ({ x, y, scale = 1, tilt = 0 }) => {
  const frame = useCurrentFrame();
  return (
    <g transform={`translate(${x} ${y}) rotate(${tilt}) scale(${scale})`}>
      {[-90, -30, 30, 90].map((d) => (
        <g key={d} fill="#c9a24a">
          <rect x={-190} y={d - 11} width={50} height={22} rx={5} />
          <rect x={140} y={d - 11} width={50} height={22} rx={5} />
        </g>
      ))}
      <rect x={-150} y={-150} width={300} height={300} rx={34} fill="#1c2436" stroke={BLUE} strokeWidth={8} />
      <rect x={-68} y={-68} width={136} height={136} rx={16} fill="#0b0f1a" stroke="#5a6684" strokeWidth={6} />
      <path d="M -120 -110 H -30 V -72 M 120 -110 H 40 V -72 M -120 110 H -30 V 72 M 120 110 H 40 V 72" stroke="#5a6684" strokeWidth={7} fill="none" />
      <path d="M 0 -40 V 40 M -40 0 H 40" stroke={GOLD} strokeWidth={9} strokeLinecap="round" />
      <circle cx={112} cy={-118} r={12} fill="#4be08a" opacity={0.6 + 0.4 * Math.sin(frame / 6)} />
    </g>
  );
};

const MiniHeli: React.FC<{ x: number; y: number; tilt: number }> = ({ x, y, tilt }) => {
  const frame = useCurrentFrame();
  const blade = 60 + Math.abs(Math.cos(frame * 0.8)) * 230;
  return (
    <g transform={`translate(${x} ${y}) rotate(${tilt})`}>
      <path d="M 90 -20 L 340 -52 L 350 -20 L 90 44 Z" fill="#8e9ab8" />
      <path d="M 320 -44 L 362 -112 L 376 -28 Z" fill="#8e9ab8" />
      <ellipse rx={150} ry={92} fill="#c9d2e6" />
      <path d="M -144 -14 Q -108 -84 -14 -80 V 0 Z" fill="#0e1422" />
      <rect x={-10} y={-136} width={20} height={56} fill="#5a6684" />
      <ellipse cy={-140} rx={290} ry={12} fill={GOLD} fillOpacity={0.2} />
      <ellipse cy={-140} rx={blade} ry={6} fill={GOLD} />
      <path d="M -64 88 V 126 M 64 88 V 126 M -136 128 H 136" stroke="#8e9ab8" strokeWidth={12} strokeLinecap="round" />
    </g>
  );
};

const Year: React.FC<{ at: number; top?: number; children: string }> = ({ at, top = 1430, children }) => (
  <Badge at={at} top={top} size={110}>{children}</Badge>
);

const Hook: React.FC<SceneProps> = () => (
  <Scene>
    <Photo src="photos/dusk-city.jpg" credit="Goh Rhy Yan / CC0" at={-30} height={940} position="36% 30%" zoom={0.12} />
  </Scene>
);

const Dorm: React.FC<SceneProps> = ({ track, sceneStart }) => {
  const frame = useCurrentFrame();
  const lamp = frame >= beat(track, "سكن", sceneStart) ? 1 : 0.25;
  return (
    <Scene>
      <Canvas>
        <rect x={130} y={640} width={800} height={800} rx={40} fill="#141c30" stroke="#5a6684" strokeWidth={8} />
        <rect x={210} y={710} width={260} height={260} rx={16} fill="#0a1024" stroke="#8e9ab8" strokeWidth={10} />
        <path d="M 340 710 V 970 M 210 840 H 470" stroke="#8e9ab8" strokeWidth={8} />
        <circle cx={410} cy={775} r={24} fill="#f4f6fb" />
        <path d="M 560 780 H 860 M 560 900 H 860" stroke="#8e9ab8" strokeWidth={12} />
        {[0, 1, 2, 3, 4, 5].map((i) => <rect key={i} x={575 + i * 34} y={694 + (i % 3) * 8} width={26} height={80 - (i % 3) * 8} fill={[BLUE, GOLD, "#c9d2e6"][i % 3]} />)}
        <path d="M 200 1230 H 860" stroke="#c9a27a" strokeWidth={30} strokeLinecap="round" />
        <path d="M 260 1245 V 1430 M 800 1245 V 1430" stroke="#8a6a4a" strokeWidth={22} />
        <path d="M 760 1212 V 1080 L 690 1010" stroke="#c9d2e6" strokeWidth={14} fill="none" strokeLinecap="round" />
        <path d="M 640 1050 L 700 980 L 740 1030 Z" fill={GOLD} />
        <path d="M 652 1060 L 730 1040 L 700 1214 H 420 Z" fill={GOLD} opacity={lamp * (0.24 + 0.05 * Math.sin(frame / 5))} />
        <Controller x={520} y={1165} scale={0.32} />
      </Canvas>
      <Badge at={beat(track, "جامعي", sceneStart)} top={1450}>غرفة سكن</Badge>
    </Scene>
  );
};

const Student: React.FC<SceneProps> = ({ track, sceneStart }) => {
  const frame = useCurrentFrame();
  const name = beat(track, "فرانك", sceneStart);
  return (
    <Scene>
      <Canvas>
        <g transform={`translate(540 ${960 + Math.sin(frame / 12) * 8})`}>
          <path d="M -260 400 V 330 Q -260 200 -100 186 H 100 Q 260 200 260 330 V 400 Z" fill="#3a4a72" />
          <rect x={-52} y={90} width={104} height={120} rx={36} fill="#d9a97c" />
          <circle r={150} fill="#e8b98d" />
          <path d="M -152 -16 A 152 152 0 0 1 152 -16 Q 80 -70 0 -66 Q -80 -70 -152 -16 Z" fill="#1c2436" />
          <g fill="none" stroke="#1c2436" strokeWidth={10}><circle cx={-54} cy={10} r={38} /><circle cx={54} cy={10} r={38} /><path d="M -16 10 H 16" /></g>
          <path d="M -36 82 Q 0 106 36 82" stroke="#7a2f2f" strokeWidth={10} fill="none" strokeLinecap="round" />
        </g>
      </Canvas>
      {frame < name
        ? <Year at={beat(track, "ألفين", sceneStart)}>2006</Year>
        : <Badge at={name} top={1430} size={84} color={BLUE}>فرانك وانغ</Badge>}
    </Scene>
  );
};

const Balance: React.FC<SceneProps> = ({ track, sceneStart }) => {
  const frame = useCurrentFrame();
  const fix = useSpring(beat(track, "تثبت", sceneStart));
  const shake = 1 - fix;
  return (
    <Scene>
      <Canvas>
        <MiniHeli x={470 + Math.sin(frame / 8) * 70 * shake} y={880 + Math.cos(frame / 6) * 50 * shake + Math.sin(frame / 9) * 7} tilt={Math.sin(frame / 7) * 24 * shake} />
        <Controller x={540} y={1330} scale={0.72 + fix * 0.08} tilt={Math.sin(frame / 14) * 3} />
        <path d="M 540 1190 V 1040" stroke={GOLD} strokeWidth={8} strokeDasharray="4 22" strokeDashoffset={frame * 2} strokeLinecap="round" opacity={fix} />
      </Canvas>
      <Label at={beat(track, "لحالها", sceneStart)}>ثابتة لحالها</Label>
    </Scene>
  );
};

const Name: React.FC<SceneProps> = ({ track, sceneStart }) => {
  const frame = useCurrentFrame();
  const at = beat(track, "دي", sceneStart);
  return (
    <Scene>
      <Pop at={Math.min(at, 12)} style={{ position: "absolute", top: 820, width: "100%", textAlign: "center" }}>
        <div dir="ltr" style={{ fontFamily: theme.font, fontWeight: 800, fontSize: 380, lineHeight: 1.2, color: theme.text, transform: `scale(${1 + Math.sin(frame / 10) * 0.03})` }}>DJI</div>
      </Pop>
    </Scene>
  );
};

const PartOnly: React.FC<SceneProps> = ({ track, sceneStart }) => {
  const frame = useCurrentFrame();
  const no = beat(track, "درونات", sceneStart);
  const part = beat(track, "قطعة", sceneStart);
  const cross = useSpring(no);
  if (frame >= part) {
    return (
      <Scene>
        <Canvas><Controller x={540} y={1020} scale={1.35} tilt={Math.sin(frame / 14) * 6} /></Canvas>
        <Badge at={part + 4} top={1430}>قطعة التحكم ✓</Badge>
      </Scene>
    );
  }
  return (
    <Scene>
      <Canvas>
        <SideDrone x={540} y={1030 + Math.sin(frame / 8) * 10} white />
        <path d={`M 300 800 L ${300 + 480 * cross} ${800 + 480 * cross}`} stroke={theme.danger} strokeWidth={34} strokeLinecap="round" opacity={cross > 0.02 ? 1 : 0} />
      </Canvas>
    </Scene>
  );
};

const Phantom: React.FC<SceneProps> = ({ track, sceneStart }) => {
  const frame = useCurrentFrame();
  const at = beat(track, "نزّل", sceneStart);
  const easy = beat(track, "سهل", sceneStart);
  if (frame >= easy) {
    return (
      <Scene>
        <Photo src="photos/field-pilot.jpg" credit="United Soybean Board / CC BY 2.0" at={easy} height={800} position="14% 50%" zoom={0.08} />
        <Badge at={beat(track, "لأي", sceneStart)} top={1430} size={92}>لأي حدا</Badge>
      </Scene>
    );
  }
  return (
    <Scene>
      <Photo src="photos/quadcopter.jpg" credit="Phantom 4 · Josh Sorenson / CC0" at={-2} height={800} position="48% 50%" zoom={0.3} />
      <Year at={Math.min(at, 30)}>2013</Year>
    </Scene>
  );
};

const Biggest: React.FC<SceneProps> = ({ track, sceneStart }) => (
  <Scene>
    <Photo src="photos/hills.jpg" credit="Jason Blackeye / CC0" at={-2} height={800} zoom={0.3} />
    <Badge at={beat(track, "أكبر", sceneStart)} top={1430} size={92}>الأولى عالمياً</Badge>
  </Scene>
);

const Fold: React.FC<SceneProps> = ({ track, sceneStart }) => {
  const frame = useCurrentFrame();
  const fold = useSpring(beat(track, "طوى", sceneStart));
  const bottle = useSpring(beat(track, "بحجم", sceneStart));
  const a = frame * 23 * (1 - fold);
  return (
    <Scene>
      <Canvas>
        <TopDrone x={540 - bottle * 190} y={1030} scale={1.05 + bottle * 0.35} angles={[a, -a, a + 50, -a - 50]} fold={fold} arrows={false} colors={[GOLD, BLUE, GOLD, BLUE]} body={Math.sin(frame / 16) * 3} />
        <g transform={`translate(${800 + (1 - bottle) * 400} 1030)`} opacity={bottle}>
          <rect x={-42} y={-290} width={84} height={60} rx={12} fill={BLUE} />
          <path d="M -36 -226 H 36 Q 40 -180 90 -140 V 230 Q 90 262 58 262 H -58 Q -90 262 -90 230 V -140 Q -40 -180 -36 -226 Z" fill="#9fc3ff" fillOpacity={0.35} stroke="#c9dcff" strokeWidth={8} />
          <path d={`M -86 -60 Q 0 ${-60 + Math.sin(frame / 8) * 26} 86 -60 V 228 Q 86 258 58 258 H -58 Q -86 258 -86 228 Z`} fill={BLUE} fillOpacity={0.6} />
        </g>
      </Canvas>
      <Year at={6}>2016</Year>
    </Scene>
  );
};

const Payoff: React.FC<SceneProps> = ({ track, sceneStart }) => {
  const frame = useCurrentFrame();
  const part = beat(track, "بقطعة", sceneStart);
  const end = beat(track, "الثبات", sceneStart);
  if (frame < part) {
    return (
      <Scene>
        <Canvas>
          <SideDrone x={540} y={1030 + Math.sin(frame / 8) * 12} tilt={Math.sin(frame / 12) * 5} white />
        </Canvas>
      </Scene>
    );
  }
  return (
    <Scene>
      <Canvas>
        <circle cx={540} cy={1000} r={290 + Math.sin(frame / 8) * 16} fill={BLUE} fillOpacity={0.12} />
        <Controller x={540} y={1000} scale={interpolate(Math.sin(frame / 15), [-1, 1], [1.05, 1.18])} tilt={Math.sin(frame / 18) * 5} />
      </Canvas>
      <Badge at={end} top={1430} size={110}>الثبات</Badge>
    </Scene>
  );
};

export const video: VideoDef = {
  id: "dji-story",
  slug: "dji-story",
  track,
  transitionSound: "sfx/whoosh.mp3",
  keywords: ["سكن", "فرانك", "وانغ", "التحكم", "الفانتوم", "أكبر", "طوى", "الثبات"],
  scenes: [
    { id: "hook", anchor: "أكبر", component: Hook },
    { id: "dorm", anchor: "بلّشت", component: Dorm },
    { id: "student", anchor: "سنة", component: Student },
    { id: "balance", anchor: "كان", component: Balance },
    { id: "name", anchor: "سمّى", component: Name },
    { id: "part", anchor: "وبالأول", component: PartOnly },
    { id: "phantom", anchor: "سنة", component: Phantom },
    { id: "biggest", anchor: "وبعد", component: Biggest },
    { id: "fold", anchor: "وبألفين", component: Fold },
    { id: "payoff", anchor: "يعني", component: Payoff },
    { id: "cta", anchor: "تابع", component: SignOff },
  ],
};
