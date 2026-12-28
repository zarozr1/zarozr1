import React from "react";
import { interpolate, useCurrentFrame } from "remotion";
import { Label, Pop, Scene, useSpring } from "../../components/Motion";
import { Badge, BigQuestion, Canvas, SignOff } from "../../components/Objects";
import type { VideoDef } from "../../components/VoiceVideo";
import { theme } from "../../lib/theme";
import { beat, type SceneProps, type VoiceTrack } from "../../lib/words";
import words from "./words.json";

const track = words as VoiceTrack;
const GOLD = theme.accent;
const BLUE = theme.highlight;
const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;

// Clip-on transmitter, seen from the front.
const Mic: React.FC<{ x: number; y: number; scale?: number; tilt?: number }> = ({ x, y, scale = 1, tilt = 0 }) => {
  const frame = useCurrentFrame();
  return (
    <g transform={`translate(${x} ${y}) rotate(${tilt}) scale(${scale})`}>
      <rect x={-120} y={-150} width={240} height={300} rx={78} fill="#1c2436" stroke="#8e9ab8" strokeWidth={8} />
      <rect x={-84} y={-112} width={168} height={112} rx={44} fill="#0b0f1a" />
      {[-48, -16, 16, 48].flatMap((dx) => [-82, -56, -30].map((dy) => <circle key={`${dx}${dy}`} cx={dx} cy={dy} r={7} fill="#5a6684" />))}
      <circle cy={62} r={15} fill="#4be08a" opacity={0.6 + 0.4 * Math.sin(frame / 7)} />
      <rect x={-46} y={104} width={92} height={14} rx={7} fill="#5a6684" />
    </g>
  );
};

const Phone: React.FC<{ x: number; y: number; scale?: number; children?: React.ReactNode }> = ({ x, y, scale = 1, children }) => (
  <g transform={`translate(${x} ${y}) scale(${scale})`}>
    <rect x={-120} y={-230} width={240} height={460} rx={42} fill="#0e1422" stroke="#c9d2e6" strokeWidth={10} />
    <rect x={-34} y={-210} width={68} height={14} rx={7} fill="#5a6684" />
    {children}
  </g>
);

// Head and shoulders, facing right.
const Person: React.FC<{ x: number; y: number; scale?: number; talk?: boolean }> = ({ x, y, scale = 1, talk = true }) => {
  const frame = useCurrentFrame();
  const open = talk ? 8 + Math.abs(Math.sin(frame / 4)) * 18 : 5;
  return (
    <g transform={`translate(${x} ${y}) scale(${scale})`}>
      <path d="M -210 400 V 270 Q -210 150 -80 140 H 80 Q 210 150 210 270 V 400 Z" fill="#3a4a72" />
      <rect x={-42} y={80} width={84} height={90} rx={30} fill="#d9a97c" />
      <circle r={125} fill="#e8b98d" />
      <path d="M -128 -10 A 128 128 0 0 1 122 -36 Q 40 -40 10 -78 Q -60 -20 -128 -10 Z" fill="#1c2436" />
      <circle cx={26} cy={2} r={10} fill="#1c2436" />
      <circle cx={86} cy={2} r={10} fill="#1c2436" />
      <ellipse cx={62} cy={58} rx={26} ry={open} fill="#7a2f2f" />
    </g>
  );
};

// Sound rings travelling right from a point, fading as they go.
const Waves: React.FC<{ x: number; y: number; reach: number; color?: string; count?: number; power?: number }> = ({
  x, y, reach, color = GOLD, count = 5, power = 1,
}) => {
  const frame = useCurrentFrame();
  return (
    <g fill="none" stroke={color} strokeLinecap="round">
      {Array.from({ length: count }, (_, i) => {
        const p = (frame / 70 + i / count) % 1;
        const r = 30 + p * reach;
        const h = r * 0.6;
        return <path key={i} d={`M ${x + r * 0.8} ${y - h} A ${r} ${r} 0 0 1 ${x + r * 0.8} ${y + h}`} strokeWidth={18 * (1 - p) + 3} opacity={(1 - p) ** 1.5 * power} />;
      })}
    </g>
  );
};

// Level bars: `level` 0..1 is loudness, `noise` makes them ragged.
const Meter: React.FC<{ x: number; y: number; w: number; h: number; level: number; color: string; noise?: number }> = ({
  x, y, w, h, level, color, noise = 0,
}) => {
  const frame = useCurrentFrame();
  const n = 13;
  return (
    <g>
      {Array.from({ length: n }, (_, i) => {
        const voice = 0.35 + 0.65 * Math.abs(Math.sin(frame / 7 + i * 0.75));
        const rough = Math.abs(Math.sin(frame * 1.7 + i * 12.9));
        const bar = Math.max(10, h * level * (voice * (1 - noise) + rough * noise));
        return <rect key={i} x={x - w / 2 + (i * w) / n} y={y - bar / 2} width={(w / n) * 0.6} height={bar} rx={6} fill={color} />;
      })}
    </g>
  );
};

const Hook: React.FC<SceneProps> = ({ track, sceneStart }) => {
  const frame = useCurrentFrame();
  const voice = beat(track, "صوتك", sceneStart);
  const phone = beat(track, "موبايلك", sceneStart);
  const shift = useSpring(voice);
  return (
    <Scene>
      <Canvas>
        <Mic x={540} y={1010 - shift * 210 + Math.sin(frame / 10) * 14} scale={1.6 - shift * 0.55} tilt={Math.sin(frame / 16) * 7} />
        {frame >= voice ? <Meter x={540} y={1130} w={640} h={230 * shift} level={1} color={GOLD} /> : null}
        {frame >= phone - 12 ? <Meter x={540} y={1400} w={640} h={120} level={0.7} color="#8792ad" noise={0.9} /> : null}
      </Canvas>
      {frame < voice ? <Badge at={beat(track, "عشرة", sceneStart)} top={1420} size={96}>10 غرام</Badge> : null}
      <Label at={phone - 6} color="#aeb8d0">مايك الموبايل</Label>
    </Scene>
  );
};

const Distance: React.FC<SceneProps> = ({ track, sceneStart }) => {
  const frame = useCurrentFrame();
  const far = beat(track, "بعد", sceneStart);
  const x = interpolate(frame, [far - 10, far + 45], [610, 900], clamp);
  return (
    <Scene>
      <Canvas>
        <Person x={250} y={920} scale={0.85} />
        <Waves x={320} y={970} reach={560} />
        <Phone x={x} y={960} scale={0.62}>
          <Meter x={0} y={10} w={180} h={240} level={interpolate(x, [610, 900], [1, 0.22])} color={GOLD} />
        </Phone>
        <path d={`M 330 1360 H ${x}`} stroke={BLUE} strokeWidth={10} strokeLinecap="round" />
        <path d={`M 330 1330 V 1390 M ${x} 1330 V 1390`} stroke={BLUE} strokeWidth={10} strokeLinecap="round" />
      </Canvas>
      <Badge at={beat(track, "بالمسافة", sceneStart)} top={1440} color={BLUE}>المسافة</Badge>
    </Scene>
  );
};

const Quarter: React.FC<SceneProps> = ({ track, sceneStart }) => {
  const frame = useCurrentFrame();
  const twice = beat(track, "المسافة", sceneStart);
  const drop = useSpring(beat(track, "ربع", sceneStart));
  const grow = useSpring(4);
  const full = 720 * grow;
  const second = full * (1 - 0.75 * drop);
  const pulse = Math.sin(frame / 6) * 6;
  return (
    <Scene>
      <Canvas>
        <rect x={210} y={1400 - full - pulse} width={270} height={full + pulse} rx={30} fill={GOLD} />
        {frame >= twice - 6 ? (
          <>
            <rect x={600} y={680} width={270} height={720} rx={30} fill="none" stroke="#5a6684" strokeWidth={6} strokeDasharray="18 16" />
            <rect x={600} y={1400 - second - pulse} width={270} height={second + pulse} rx={30} fill={BLUE} />
          </>
        ) : null}
      </Canvas>
      <Badge at={4} top={1430} left={140} width={410} size={60}>متر</Badge>
      <Badge at={twice - 4} top={1430} left={530} width={410} size={60} color={BLUE}>مترين</Badge>
      <Pop at={beat(track, "ربع", sceneStart)} style={{ position: "absolute", top: 830, left: 600, width: 270, textAlign: "center" }}>
        <div style={{ fontFamily: theme.font, fontWeight: 800, fontSize: 170, lineHeight: 1.2, color: theme.text }}>¼</div>
      </Pop>
    </Scene>
  );
};

const Street: React.FC<SceneProps> = ({ track, sceneStart }) => {
  const frame = useCurrentFrame();
  const noise = beat(track, "الشارع", sceneStart);
  const loud = interpolate(frame, [noise - 8, noise + 10], [0, 1], clamp);
  return (
    <Scene>
      <Canvas>
        <Person x={200} y={830} scale={0.62} />
        <Waves x={250} y={870} reach={400} power={0.6} />
        <Phone x={800} y={880} scale={0.8}>
          <Meter x={0} y={10} w={190} h={330} level={0.25 + loud * 0.75} color={loud > 0.5 ? theme.danger : GOLD} noise={loud} />
        </Phone>
        <path d="M 60 1450 H 940" stroke="#5a6684" strokeWidth={12} strokeLinecap="round" />
        {[0, 1].map((i) => {
          const x = ((frame * 9 + i * 640) % 1300) - 160;
          return (
            <g key={i} transform={`translate(${x} 1400)`} opacity={0.35 + loud * 0.65}>
              <path d="M -130 10 V -40 Q -130 -58 -105 -60 L -65 -64 L -30 -120 H 55 L 95 -62 Q 135 -56 135 -30 V 10 Z" fill={i ? BLUE : theme.danger} />
              <circle cx={-72} cy={14} r={30} fill="#0b0f1a" stroke="#c9d2e6" strokeWidth={8} />
              <circle cx={76} cy={14} r={30} fill="#0b0f1a" stroke="#c9d2e6" strokeWidth={8} />
            </g>
          );
        })}
      </Canvas>
      <Badge at={beat(track, "مترين", sceneStart)} top={1130} left={250} width={420} size={56} color={BLUE}>2 متر</Badge>
      <Label at={noise} color={theme.danger}>الشارع أعلى منك</Label>
    </Scene>
  );
};

const Clip: React.FC<SceneProps> = ({ track, sceneStart }) => {
  const frame = useCurrentFrame();
  const land = useSpring(beat(track, "بتعلّقه", sceneStart));
  const near = beat(track, "قريب", sceneStart);
  return (
    <Scene>
      <Canvas>
        <Person x={500} y={900} scale={1.4} />
        <Mic x={560 + (1 - land) * 300} y={1210 - (1 - land) * 380 + Math.sin(frame / 12) * 4} scale={0.5 + (1 - land) * 0.5} tilt={(1 - land) * 24} />
        {frame >= near ? <path d="M 700 985 V 1210 M 672 1012 L 700 982 L 728 1012 M 672 1184 L 700 1214 L 728 1184" stroke={GOLD} strokeWidth={12} fill="none" strokeLinecap="round" strokeLinejoin="round" /> : null}
      </Canvas>
      <Badge at={near} top={1450}>قريب من تمك</Badge>
    </Scene>
  );
};

const Radio: React.FC<SceneProps> = ({ track, sceneStart }) => {
  const frame = useCurrentFrame();
  const bits = beat(track, "لأرقام", sceneStart);
  const send = beat(track, "وبيبعتها", sceneStart);
  return (
    <Scene>
      <Canvas>
        <Mic x={210} y={960} scale={0.9} />
        <Phone x={840} y={960} scale={0.72}>
          {frame >= send + 24 ? <Meter x={0} y={10} w={190} h={260} level={1} color={GOLD} /> : null}
        </Phone>
        {frame < bits ? <Meter x={540} y={960} w={300} h={260} level={1} color={GOLD} /> : null}
        {frame >= bits
          ? Array.from({ length: 6 }, (_, i) => {
              const p = frame < send ? i / 6 : (i / 6 + (frame - send) / 60) % 1;
              return (
                <text key={i} x={350 + p * 380} y={980 + Math.sin(p * 9 + frame / 9) * 46} fontFamily={theme.mono} fontSize={76} fontWeight={700} fill={BLUE} textAnchor="middle" opacity={Math.min(1, Math.sin(p * Math.PI) * 2 + 0.25)}>
                  {(i * 5) % 3 === 0 ? 1 : 0}
                </text>
              );
            })
          : null}
      </Canvas>
      {frame < send
        ? <Badge at={bits} top={1400} color={BLUE}>صوت ← أرقام</Badge>
        : <Badge at={beat(track, "لاسلكي", sceneStart)} top={1400}>لاسلكي</Badge>}
    </Scene>
  );
};

const Walk: React.FC<SceneProps> = ({ track, sceneStart }) => {
  const frame = useCurrentFrame();
  const x = interpolate(frame, [0, beat(track, "وصوتك", sceneStart)], [610, 240], clamp);
  return (
    <Scene>
      <Canvas>
        <g transform={`translate(0 ${-Math.abs(Math.sin(frame / 7)) * 16})`}>
          <Person x={x} y={920} scale={0.72} />
          <Mic x={x + 24} y={1080} scale={0.26} />
        </g>
        <path d={`M ${x + 170} 1000 H 720`} stroke={BLUE} strokeWidth={8} strokeDasharray="4 26" strokeDashoffset={-frame * 3} strokeLinecap="round" />
        <Phone x={840} y={960} scale={0.8}>
          <Meter x={0} y={10} w={190} h={280} level={1} color={GOLD} />
        </Phone>
      </Canvas>
      <Badge at={beat(track, "قريب", sceneStart)} top={1400}>صوتك قريب</Badge>
    </Scene>
  );
};

const Tip: React.FC<SceneProps> = ({ track, sceneStart }) => {
  const frame = useCurrentFrame();
  const near = useSpring(beat(track, "قرّب", sceneStart));
  return (
    <Scene>
      <Canvas>
        <Person x={270} y={930} scale={0.95} />
        <Waves x={350} y={985} reach={420} />
        <Phone x={860 - near * 270} y={990 + Math.sin(frame / 9) * 8} scale={0.66}>
          <Meter x={0} y={10} w={190} h={300} level={0.2 + near * 0.8} color={near > 0.5 ? GOLD : "#8792ad"} />
        </Phone>
      </Canvas>
      {frame < beat(track, "قرّب", sceneStart)
        ? <Badge at={beat(track, "أغلى", sceneStart)} top={1440} color={theme.danger}>مايك أغلى ✕</Badge>
        : <Badge at={beat(track, "قرّب", sceneStart)} top={1440}>قرّب المايك ✓</Badge>}
    </Scene>
  );
};

export const video: VideoDef = {
  id: "wireless-mic",
  slug: "wireless-mic",
  track,
  transitionSound: "sfx/whoosh.mp3",
  keywords: ["عشرة", "أوضح", "بالمسافة", "ربع", "الشارع", "قريب", "لأرقام", "لاسلكي", "قرّب"],
  scenes: [
    { id: "hook", anchor: "قطعة", component: Hook },
    { id: "how", anchor: "كيف", component: BigQuestion },
    { id: "distance", anchor: "السر", component: Distance },
    { id: "quarter", anchor: "وإذا", component: Quarter },
    { id: "street", anchor: "يعني", component: Street },
    { id: "clip", anchor: "المايك", component: Clip },
    { id: "radio", anchor: "بيلقط", component: Radio },
    { id: "walk", anchor: "فبتبعد", component: Walk },
    { id: "tip", anchor: "لهيك", component: Tip },
    { id: "cta", anchor: "تابع", component: SignOff },
  ],
};
