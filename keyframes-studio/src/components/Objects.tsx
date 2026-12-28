// Reusable objects for the Leesh.tech videos: drones, photos, badges, sign-off.
import React from "react";
import { Img, interpolate, staticFile, useCurrentFrame, useVideoConfig } from "remotion";
import { isArabic } from "../lib/text";
import { theme } from "../lib/theme";
import { Pop, Scene } from "./Motion";

export const Canvas: React.FC<{ children: React.ReactNode }> = ({ children }) => (
  <svg width={1080} height={1920} style={{ position: "absolute" }}>
    {children}
  </svg>
);

type Four<T> = [T, T, T, T];
const CORNERS: Four<[number, number]> = [[1, -1], [-1, -1], [-1, 1], [1, 1]];

// Curved arrow around a propeller. dir 1 = clockwise.
const SpinArrow: React.FC<{ r: number; dir: number; color: string }> = ({ r, dir, color }) => (
  <g transform={`scale(${dir} 1)`} fill="none" stroke={color} strokeWidth={12} strokeLinecap="round" strokeLinejoin="round">
    <path d={`M ${-r * 0.87} ${-r * 0.5} A ${r} ${r} 0 0 1 ${r * 0.87} ${-r * 0.5}`} />
    <path d={`M ${r * 0.87 - 34} ${-r * 0.5 - 14} L ${r * 0.87} ${-r * 0.5} L ${r * 0.87 + 8} ${-r * 0.5 - 40}`} />
  </g>
);

export const Propeller: React.FC<{ angle: number; r?: number; color?: string; dir?: number; arrow?: boolean; glow?: number }> = ({
  angle, r = 120, color = theme.text, dir = 1, arrow = true, glow = 0,
}) => (
  <g>
    <circle r={r} fill={color} fillOpacity={0.1 + glow * 0.18} stroke={color} strokeOpacity={0.35 + glow * 0.4} strokeWidth={3} />
    <g transform={`rotate(${angle})`} fill={color}>
      <path d={`M 0 -8 C ${r * 0.4} -26 ${r * 0.85} -20 ${r * 0.96} -4 C ${r * 0.8} 10 ${r * 0.3} 12 0 8 Z`} />
      <path d={`M 0 8 C ${-r * 0.4} 26 ${-r * 0.85} 20 ${-r * 0.96} 4 C ${-r * 0.8} -10 ${-r * 0.3} -12 0 -8 Z`} />
    </g>
    <circle r={17} fill="#0e1422" stroke={color} strokeWidth={5} />
    {arrow ? <SpinArrow r={r + 30} dir={dir} color={color} /> : null}
  </g>
);

// Seen from above, nose up. Order: front-right, front-left, back-left, back-right.
export const TopDrone: React.FC<{
  x?: number; y?: number; scale?: number; body?: number; fold?: number; arrows?: boolean;
  angles: Four<number>; dirs?: Four<number>; colors?: Four<string>; glow?: Four<number>;
}> = ({
  x = 540, y = 1050, scale = 1, body = 0, fold = 0, arrows = true, angles,
  dirs = [1, -1, 1, -1], colors = [theme.text, theme.text, theme.text, theme.text], glow = [0, 0, 0, 0],
}) => {
  const reachX = 225 - fold * 150;
  const reachY = 225 - fold * 95;
  return (
    <g transform={`translate(${x} ${y}) rotate(${body}) scale(${scale})`}>
      {CORNERS.map(([sx, sy], i) => (
        <line key={i} x1={sx * 45} y1={sy * 70} x2={sx * reachX} y2={sy * reachY} stroke="#5a6684" strokeWidth={28} strokeLinecap="round" />
      ))}
      <rect x={-78} y={-135} width={156} height={270} rx={62} fill="#c9d2e6" />
      <rect x={-52} y={-60} width={104} height={150} rx={30} fill="#8e9ab8" />
      <circle cy={-118} r={26} fill="#0e1422" stroke={theme.highlight} strokeWidth={8} />
      {CORNERS.map(([sx, sy], i) => (
        <g key={i} transform={`translate(${sx * reachX} ${sy * reachY})`}>
          <Propeller angle={angles[i]} dir={dirs[i]} color={colors[i]} glow={glow[i]} arrow={arrows} r={120 - fold * 70} />
        </g>
      ))}
    </g>
  );
};

// Seen from the side, nose to the left.
export const SideDrone: React.FC<{ x: number; y: number; tilt?: number; scale?: number; rear?: number; white?: boolean }> = ({
  x, y, tilt = 0, scale = 1, rear = 0, white = false,
}) => {
  const frame = useCurrentFrame();
  const blade = 60 + Math.abs(Math.cos(frame * 0.9)) * 90;
  const shell = white ? "#f4f6fb" : "#c9d2e6";
  return (
    <g transform={`translate(${x} ${y}) rotate(${tilt}) scale(${scale})`}>
      {[-1, 1].map((s) => {
        const hot = s === 1 ? rear : 0;
        return (
          <g key={s} transform={`translate(${s * 250} 0)`}>
            <line x1={-s * 150} y1={6} x2={0} y2={-10} stroke="#8e9ab8" strokeWidth={26} strokeLinecap="round" />
            <rect x={-20} y={-66} width={40} height={70} rx={10} fill="#5a6684" />
            <ellipse cy={-74} rx={150} ry={13} fill={hot ? theme.accent : theme.text} fillOpacity={0.16 + hot * 0.4} />
            <ellipse cy={-74} rx={blade} ry={7} fill={hot ? theme.accent : theme.text} />
          </g>
        );
      })}
      <path d="M -150 -34 Q 0 -100 150 -34 L 130 40 Q 0 66 -130 40 Z" fill={shell} />
      <rect x={-120} y={36} width={66} height={52} rx={14} fill="#2a3550" />
      <circle cx={-104} cy={62} r={19} fill="#05070c" stroke={theme.highlight} strokeWidth={6} />
      <path d="M -40 48 L -62 128 M 70 48 L 92 128 M -90 128 H 122" stroke="#8e9ab8" strokeWidth={12} strokeLinecap="round" fill="none" />
    </g>
  );
};

// Real photo in a rounded card, slowly zooming, with its credit on the picture.
export const Photo: React.FC<{
  src: string; credit: string; at?: number; top?: number; height?: number; width?: number; position?: string; zoom?: number;
}> = ({ src, credit, at = 0, top = 600, height = 880, width = 820, position = "50% 50%", zoom = 0.16 }) => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const z = interpolate(frame, [at, Math.max(at + 1, durationInFrames)], [1.04, 1.04 + zoom], { extrapolateLeft: "clamp" });
  return (
    <Pop at={at - 6} from="up" style={{ position: "absolute", top, left: 540 - width / 2, width, height }}>
      <div style={{ width, height, borderRadius: 48, overflow: "hidden", border: `5px solid ${theme.accent}`, position: "relative", boxSizing: "border-box" }}>
        <Img src={staticFile(src)} style={{ width: "100%", height: "100%", objectFit: "cover", objectPosition: position, transform: `scale(${z})` }} />
        <div dir="ltr" style={{ position: "absolute", left: 24, bottom: 18, fontFamily: theme.font, fontSize: 22, color: "#fff", background: "rgba(0,0,0,0.6)", padding: "4px 14px", borderRadius: 10 }}>
          {credit}
        </div>
      </div>
    </Pop>
  );
};

export const Badge: React.FC<{ at: number; top: number; children: string; color?: string; size?: number; left?: number; width?: number }> = ({
  at, top, children, color = theme.accent, size = 72, left = 0, width = 1080,
}) => (
  <Pop at={at} style={{ position: "absolute", top, left, width, display: "flex", justifyContent: "center" }}>
    <div dir={isArabic(children) ? "rtl" : "ltr"} style={{ fontFamily: theme.font, fontWeight: 800, fontSize: size, lineHeight: 1.4, color: theme.bg, background: color, padding: isArabic(children) ? "0 44px 0.24em" : "6px 44px", borderRadius: 28, whiteSpace: "nowrap" }}>
      {children}
    </div>
  </Pop>
);

export const BigQuestion: React.FC = () => {
  const frame = useCurrentFrame();
  return (
    <Scene>
      <Pop at={-4} style={{ position: "absolute", top: 640, width: "100%", textAlign: "center" }}>
        <div style={{ fontFamily: theme.font, fontWeight: 800, fontSize: 560, lineHeight: 1.4, color: theme.accent, transform: `rotate(${Math.sin(frame / 9) * 9}deg)` }}>؟</div>
      </Pop>
    </Scene>
  );
};

// Sign-off. The name is plain text until the real logo file is in public/.
export const SignOff: React.FC = () => {
  const frame = useCurrentFrame();
  return (
    <Scene>
      <Pop at={-4} style={{ position: "absolute", top: 820, width: "100%", textAlign: "center" }}>
        <div dir="ltr" style={{ fontFamily: theme.font, fontWeight: 800, fontSize: 150, letterSpacing: -5, color: theme.text }}>
          Leesh<span style={{ color: theme.accent }}>.tech</span>
        </div>
      </Pop>
      <Pop at={10} style={{ position: "absolute", top: 1090, width: "100%", display: "flex", justifyContent: "center" }}>
        <div dir="rtl" style={{ fontFamily: theme.font, fontWeight: 800, fontSize: 76, lineHeight: 1.4, color: "#fff", background: theme.highlight, padding: "16px 120px", borderRadius: 28, transform: `scale(${1 + Math.sin(frame / 7) * 0.05})` }}>متابعة</div>
      </Pop>
    </Scene>
  );
};
