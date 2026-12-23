// Ready-made collage props in ink tones plus one accent part. For real photo
// cut-outs use <Cutout src="slug/file.png" /> instead.
import React, { useId } from "react";
import { paper as p } from "../lib/theme";

const useGid = () => useId().replace(/[^a-zA-Z0-9]/g, "");

// Metal/wood shading plus print grain, shared by every prop.
const Defs: React.FC<{ id: string }> = ({ id }) => (
  <defs>
    <linearGradient id={`${id}m`} x1="0" x2="1">
      <stop offset="0" stopColor="#4a4738" />
      <stop offset="0.3" stopColor="#cfc8a4" />
      <stop offset="0.55" stopColor="#8f8a6c" />
      <stop offset="1" stopColor="#37352a" />
    </linearGradient>
    <linearGradient id={`${id}a`} x1="0" x2="1" y2="1">
      <stop offset="0" stopColor="#74dc3b" />
      <stop offset="1" stopColor="#3b9a16" />
    </linearGradient>
    <filter id={`${id}g`} x="-5%" y="-5%" width="110%" height="110%">
      <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves={2} seed={7} result="n" />
      <feColorMatrix in="n" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -1.6 1.05" result="d" />
      <feComposite in="d" in2="SourceAlpha" operator="in" result="k" />
      <feMerge><feMergeNode in="SourceGraphic" /><feMergeNode in="k" /></feMerge>
    </filter>
  </defs>
);

const Svg: React.FC<{ box: string; id: string; children: React.ReactNode }> = ({ box, id, children }) => (
  <svg viewBox={box} width="100%" style={{ display: "block", overflow: "visible" }}>
    <Defs id={id} />
    <g filter={`url(#${id}g)`}>{children}</g>
  </svg>
);

export const Phone: React.FC<{ children?: React.ReactNode }> = ({ children }) => {
  const id = useGid();
  return (
    <Svg box="0 0 300 600" id={id}>
      <rect width={300} height={600} rx={46} fill={p.ink} />
      <rect x={5} y={5} width={290} height={590} rx={42} fill="none" stroke={p.mid} strokeWidth={3} />
      <rect x={16} y={16} width={268} height={568} rx={34} fill={`url(#${id}a)`} />
      <rect x={110} y={30} width={80} height={20} rx={10} fill={p.ink} />
      {children}
    </Svg>
  );
};

// `level` 0..1: how much sand has fallen.
export const Hourglass: React.FC<{ level: number }> = ({ level }) => {
  const id = useGid();
  const top = 90 + 190 * level;
  const bottom = 560 - 150 * level;
  return (
    <Svg box="0 0 420 640" id={id}>
      <clipPath id={`${id}t`}><path d="M95 70 H325 C325 210 225 260 218 320 H202 C195 260 95 210 95 70Z" /></clipPath>
      <clipPath id={`${id}b`}><path d="M202 320 H218 C225 380 325 430 325 570 H95 C95 430 195 380 202 320Z" /></clipPath>
      <path d="M95 70 H325 C325 210 225 260 218 320 C225 380 325 430 325 570 H95 C95 430 195 380 202 320 C195 260 95 210 95 70Z" fill="#f4eec9" fillOpacity={0.75} stroke={p.mid} strokeWidth={6} />
      <rect x={90} y={top} width={240} height={240} fill={`url(#${id}a)`} clipPath={`url(#${id}t)`} />
      <path d={`M60 580 Q210 ${bottom - 60} 360 580Z`} fill={`url(#${id}a)`} clipPath={`url(#${id}b)`} />
      {level < 0.98 ? <rect x={207} y={300} width={6} height={260} fill={p.accent} /> : null}
      <path d="M125 90 C130 170 160 210 185 245" stroke="#fff" strokeOpacity={0.7} strokeWidth={8} fill="none" strokeLinecap="round" />
      {[45, 353].map((x) => (
        <g key={x} fill={`url(#${id}m)`}>
          <rect x={x} y={60} width={22} height={520} rx={8} />
          {[150, 310, 470].map((y) => <rect key={y} x={x - 7} y={y} width={36} height={26} rx={12} />)}
        </g>
      ))}
      {[18, 570].map((y) => (
        <g key={y} fill={`url(#${id}m)`}>
          <rect x={10} y={y} width={400} height={30} rx={14} />
          <rect x={30} y={y + (y < 100 ? 30 : -18)} width={360} height={18} rx={8} />
        </g>
      ))}
    </Svg>
  );
};

export const Stopwatch: React.FC<{ turns: number }> = ({ turns }) => {
  const id = useGid();
  return (
    <Svg box="0 0 460 560" id={id}>
      <rect x={205} y={20} width={50} height={70} rx={8} fill={`url(#${id}m)`} />
      <rect x={185} y={0} width={90} height={36} rx={12} fill={`url(#${id}m)`} />
      <rect x={365} y={95} width={36} height={60} rx={10} fill={`url(#${id}m)`} transform="rotate(42 383 125)" />
      <circle cx={230} cy={325} r={225} fill={`url(#${id}m)`} />
      <circle cx={230} cy={325} r={205} fill={p.ink} />
      <circle cx={230} cy={325} r={190} fill={`url(#${id}a)`} />
      {Array.from({ length: 60 }, (_, i) => (
        <line key={i} x1={230} y1={145} x2={230} y2={i % 5 ? 156 : 175} stroke={i % 5 ? p.accentDark : "#f6f1d0"} strokeWidth={i % 5 ? 3 : 7} transform={`rotate(${i * 6} 230 325)`} />
      ))}
      <path d="M224 365 L230 165 L236 365Z" fill="#f6f1d0" transform={`rotate(${turns * 360} 230 325)`} />
      <path d="M222 345 L230 230 L238 345Z" fill={p.ink} transform={`rotate(${turns * 30 + 60} 230 325)`} />
      <circle cx={230} cy={325} r={16} fill={p.ink} />
    </Svg>
  );
};

// `on` 1 = accent screen, 0 = dead screen (shrinks to a line on the way).
export const Television: React.FC<{ on: number }> = ({ on }) => {
  const id = useGid();
  return (
    <Svg box="0 0 700 640" id={id}>
      <path d="M330 130 L210 5 M360 130 L500 15" stroke={p.ink} strokeWidth={9} strokeLinecap="round" />
      <ellipse cx={345} cy={135} rx={80} ry={28} fill={p.ink} />
      <path d="M110 590 L90 640 M590 590 L610 640" stroke={p.ink} strokeWidth={24} strokeLinecap="round" />
      <rect x={10} y={130} width={680} height={470} rx={42} fill={`url(#${id}m)`} />
      <rect x={28} y={148} width={644} height={434} rx={30} fill="#6b6750" />
      <rect x={50} y={170} width={450} height={390} rx={60} fill={p.ink} />
      <rect x={68} y={188} width={414} height={354} rx={50} fill="#17190f" />
      <rect x={68} y={188 + 177 * (1 - on)} width={414} height={Math.max(0, 354 * on)} rx={Math.min(50, 177 * on)} fill={`url(#${id}a)`} />
      <path d="M100 250 Q105 215 150 212" stroke="#fff" strokeOpacity={0.5} strokeWidth={9} fill="none" strokeLinecap="round" />
      {[235, 335].map((y) => (
        <g key={y}><circle cx={585} cy={y} r={38} fill={p.ink} /><circle cx={585} cy={y} r={28} fill={`url(#${id}m)`} /><rect x={581} y={y - 26} width={8} height={30} fill={p.ink} /></g>
      ))}
      {[410, 440, 470, 500, 530].map((y) => <rect key={y} x={540} y={y} width={95} height={10} rx={5} fill={p.ink} />)}
    </Svg>
  );
};

// `open` 0..1
export const Scissors: React.FC<{ open: number }> = ({ open }) => {
  const id = useGid();
  const blade = (dir: 1 | -1) => (
    <g transform={`rotate(${dir * (4 + open * 20)} 150 270)`}>
      <path d={`M${150 - dir * 16} 300 L150 0 L${150 + dir * 20} 290Z`} fill={`url(#${id}m)`} stroke={p.ink} strokeWidth={3} />
      <path d={`M150 270 Q${150 - dir * 10} 380 ${150 - dir * 55} 420`} stroke={p.accentDark} strokeWidth={26} fill="none" />
      <ellipse cx={150 - dir * 70} cy={485} rx={48} ry={68} fill="none" stroke={`url(#${id}a)`} strokeWidth={26} />
    </g>
  );
  return <Svg box="0 0 300 560" id={id}>{blade(1)}{blade(-1)}<circle cx={150} cy={270} r={13} fill={p.ink} /></Svg>;
};

export const Polaroid: React.FC<{ src?: React.ReactNode; tone?: number }> = ({ src, tone = 0 }) => {
  const id = useGid();
  return (
    <Svg box="0 0 300 360" id={id}>
      <rect width={300} height={360} rx={5} fill="#f8f4dd" />
      <rect x={20} y={20} width={260} height={260} fill={["#4a4738", "#8f8a6c", "#2b2a20"][tone % 3]} />
      {src ?? (
        <g>
          <circle cx={215} cy={80} r={26} fill={p.accent} />
          <path d="M20 280 V220 L95 125 L155 200 L195 160 L280 250 V280Z" fill="#cfc8a4" />
          <path d="M95 125 L155 200 L125 215 L100 180Z" fill="#8f8a6c" />
        </g>
      )}
    </Svg>
  );
};

export const Laptop: React.FC<{ children?: React.ReactNode }> = ({ children }) => {
  const id = useGid();
  return (
    <Svg box="0 0 900 600" id={id}>
      <rect x={90} y={0} width={720} height={500} rx={28} fill={p.ink} />
      <rect x={112} y={22} width={676} height={450} rx={10} fill="#1d1e15" />
      {children}
      <path d="M20 500 H880 L900 545 Q900 565 875 565 H25 Q0 565 0 545Z" fill={`url(#${id}m)`} />
      <rect x={380} y={500} width={140} height={16} rx={8} fill={p.ink} />
    </Svg>
  );
};

// Upright battery. `level` 0..1; turns dark when nearly empty.
export const Battery: React.FC<{ level: number }> = ({ level }) => {
  const id = useGid();
  const h = Math.max(0, Math.min(1, level)) * 500;
  return (
    <Svg box="0 0 340 640" id={id}>
      <rect x={110} y={0} width={120} height={60} rx={14} fill={`url(#${id}m)`} />
      <rect x={0} y={45} width={340} height={595} rx={52} fill={`url(#${id}m)`} />
      <rect x={24} y={70} width={292} height={545} rx={36} fill="#1d1e15" />
      <rect x={46} y={592 - h} width={248} height={h} rx={Math.min(18, h / 2)} fill={level < 0.15 ? p.mid : `url(#${id}a)`} />
      <rect x={60} y={95} width={26} height={490} rx={13} fill="#fff" fillOpacity={0.16} />
    </Svg>
  );
};

// `wave` is a running phase; rings grow out of the antenna.
export const Tower: React.FC<{ wave: number }> = ({ wave }) => {
  const id = useGid();
  return (
    <Svg box="0 0 600 760" id={id}>
      {[0, 1, 2].map((i) => {
        const k = (wave + i / 3) % 1;
        const r = 50 + k * 230;
        return (
          <g key={i} fill="none" stroke={p.accent} strokeWidth={20} strokeLinecap="round" opacity={1 - k}>
            <path d={`M${300 + r * 0.75} ${150 - r * 0.66} A${r} ${r} 0 0 1 ${300 + r * 0.75} ${150 + r * 0.66}`} />
            <path d={`M${300 - r * 0.75} ${150 - r * 0.66} A${r} ${r} 0 0 0 ${300 - r * 0.75} ${150 + r * 0.66}`} />
          </g>
        );
      })}
      <path d="M300 170 L150 750 M300 170 L450 750" stroke={`url(#${id}m)`} strokeWidth={26} strokeLinecap="round" />
      <path d="M262 320 H338 M233 440 H367 M202 560 H398 M172 670 H428 M262 320 L367 440 M338 320 L233 440 M233 440 L398 560 M367 440 L202 560 M202 560 L428 670 M398 560 L172 670" stroke={p.ink} strokeWidth={13} strokeLinecap="round" />
      <circle cx={300} cy={150} r={34} fill={`url(#${id}a)`} stroke={p.ink} strokeWidth={8} />
    </Svg>
  );
};

// `bars` 0..4: how many signal bars are lit.
export const SignalBars: React.FC<{ bars: number }> = ({ bars }) => {
  const id = useGid();
  return (
    <Svg box="0 0 560 440" id={id}>
      {[0, 1, 2, 3].map((i) => {
        const h = 110 + i * 110;
        const k = Math.max(0, Math.min(1, bars - i));
        return (
          <g key={i}>
            <rect x={i * 145} y={440 - h} width={115} height={h} rx={18} fill={p.ink} />
            <rect x={i * 145 + 12} y={440 - h * k + 12 * k} width={91} height={Math.max(0, h * k - 24 * k)} rx={10} fill={`url(#${id}a)`} />
          </g>
        );
      })}
    </Svg>
  );
};

export const Thermometer: React.FC<{ level: number }> = ({ level }) => {
  const id = useGid();
  const h = 60 + level * 380;
  return (
    <Svg box="0 0 260 720" id={id}>
      <rect x={60} y={0} width={140} height={600} rx={70} fill={`url(#${id}m)`} />
      <circle cx={130} cy={590} r={125} fill={`url(#${id}m)`} />
      <rect x={84} y={24} width={92} height={560} rx={46} fill="#f4eec9" />
      <circle cx={130} cy={590} r={98} fill={`url(#${id}a)`} />
      <rect x={104} y={560 - h} width={52} height={h + 20} rx={26} fill={`url(#${id}a)`} />
      {[0, 1, 2, 3, 4, 5, 6].map((i) => <rect key={i} x={150} y={80 + i * 60} width={i % 2 ? 18 : 28} height={6} rx={3} fill={p.ink} />)}
      <ellipse cx={95} cy={555} rx={16} ry={28} fill="#fff" fillOpacity={0.5} />
    </Svg>
  );
};

// `rays` 0..1 ray length, `spin` in degrees.
export const Sun: React.FC<{ rays?: number; spin?: number }> = ({ rays = 1, spin = 0 }) => {
  const id = useGid();
  return (
    <Svg box="0 0 600 600" id={id}>
      <g transform={`rotate(${spin} 300 300)`}>
        {Array.from({ length: 12 }, (_, i) => (
          <path key={i} d={`M272 ${130 - 0} L300 ${130 - 120 * rays} L328 130Z`} fill={i % 2 ? p.ink : p.mid} transform={`rotate(${i * 30} 300 300)`} />
        ))}
      </g>
      <circle cx={300} cy={300} r={155} fill={`url(#${id}a)`} stroke={p.ink} strokeWidth={8} />
    </Svg>
  );
};

export const PaperPlane: React.FC = () => {
  const id = useGid();
  return (
    <Svg box="0 0 640 480" id={id}>
      <path d="M0 230 L640 0 L420 470 L270 320Z" fill="#f8f4dd" stroke={p.ink} strokeWidth={5} strokeLinejoin="round" />
      <path d="M640 0 L270 320 L250 460 L345 392Z" fill={`url(#${id}a)`} stroke={p.ink} strokeWidth={5} strokeLinejoin="round" />
      <path d="M640 0 L0 230 L190 270Z" fill="#cfc8a4" />
    </Svg>
  );
};

// Brightness slider; `value` 0..1.
export const Slider: React.FC<{ value: number }> = ({ value }) => {
  const id = useGid();
  const y = 660 - value * 560;
  return (
    <Svg box="0 0 300 760" id={id}>
      <rect width={300} height={760} rx={110} fill={`url(#${id}m)`} />
      <rect x={22} y={22} width={256} height={716} rx={92} fill="#1d1e15" />
      <clipPath id={`${id}s`}><rect x={22} y={22} width={256} height={716} rx={92} /></clipPath>
      <rect x={22} y={y} width={256} height={760 - y} fill={`url(#${id}a)`} clipPath={`url(#${id}s)`} />
      <g transform="translate(150 640)" stroke="#f8f4dd" strokeWidth={12} strokeLinecap="round">
        <circle r={24} fill="#f8f4dd" stroke="none" />
        {Array.from({ length: 8 }, (_, i) => <path key={i} d="M0 -40 V-56" transform={`rotate(${i * 45})`} />)}
      </g>
    </Svg>
  );
};

export const Bookmark: React.FC = () => {
  const id = useGid();
  return (
    <Svg box="0 0 320 460" id={id}>
      <path d="M20 0 H300 Q320 0 320 20 V460 L160 330 L0 460 V20 Q0 0 20 0Z" fill={`url(#${id}a)`} stroke={p.ink} strokeWidth={10} strokeLinejoin="round" />
    </Svg>
  );
};
