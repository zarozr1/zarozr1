// Pieces of the comic 3D style (keyframes/07-comic-3d.md): the shot itself,
// a sticker for a number, and a burst for one big hit.
import React from "react";
import { AbsoluteFill, Easing, OffthreadVideo, interpolate, staticFile, useCurrentFrame } from "remotion";
import { isArabic } from "../lib/text";
import { INK, YELLOW, theme } from "../lib/theme";
import { useSpring } from "./Motion";

const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;

// Full-screen Blender shot. The cut lands with a small punch instead of a fade.
export const Shot: React.FC<{ src: string; children?: React.ReactNode }> = ({ src, children }) => {
  const frame = useCurrentFrame();
  const s = interpolate(frame, [0, 10], [1.05, 1], { ...clamp, easing: Easing.out(Easing.cubic) });
  return (
    <AbsoluteFill style={{ background: "#2f8068", overflow: "hidden" }}>
      <OffthreadVideo muted src={staticFile(src)} style={{ width: "100%", height: "100%", objectFit: "cover", transform: `scale(${s})` }} />
      {children}
    </AbsoluteFill>
  );
};

export const Sticker: React.FC<{ at: number; until?: number; x: number; y: number; size?: number; color?: string; tilt?: number; children: string }> = ({
  at, until = Infinity, x, y, size = 92, color = YELLOW, tilt = -3, children,
}) => {
  const frame = useCurrentFrame();
  const s = useSpring(at);
  if (frame < at || frame >= until) return null;
  const ar = isArabic(children);
  return (
    <div style={{ position: "absolute", left: x, top: y, transform: `translate(-50%, -50%) rotate(${tilt}deg) scale(${s})` }}>
      <div dir={ar ? "rtl" : "ltr"} style={{
        fontFamily: theme.font, fontWeight: 800, fontSize: size, lineHeight: 1.3, whiteSpace: "nowrap", color: INK, background: color,
        padding: ar ? "0 0.42em 0.22em" : "0.04em 0.42em", border: `9px solid ${INK}`, borderRadius: 26, boxShadow: `10px 12px 0 ${INK}`,
      }}>{children}</div>
    </div>
  );
};

// A spiky star with one word, for a landing or a break. Gone in half a second.
export const Burst: React.FC<{ at: number; x: number; y: number; r?: number; children: string }> = ({ at, x, y, r = 210, children }) => {
  const frame = useCurrentFrame() - at;
  if (frame < 0 || frame > 34) return null;
  const s = interpolate(frame, [0, 5, 9, 28, 34], [0.3, 1.15, 1, 1.04, 0], clamp);
  const pts = Array.from({ length: 24 }, (_, i) => {
    const a = (i / 24) * Math.PI * 2;
    const k = r * (i % 2 ? 0.68 : 1 + 0.16 * Math.sin(i * 2.3));
    return `${(Math.cos(a) * k * 1.25).toFixed(1)},${(Math.sin(a) * k).toFixed(1)}`;
  }).join(" ");
  return (
    <div style={{ position: "absolute", left: x, top: y, transform: `scale(${s}) rotate(-8deg)` }}>
      <svg width={1} height={1} style={{ overflow: "visible", position: "absolute" }}>
        <polygon points={pts} fill={YELLOW} stroke={INK} strokeWidth={12} strokeLinejoin="round" />
      </svg>
      <div dir="rtl" style={{ position: "absolute", transform: "translate(-50%, -56%)", fontFamily: theme.font, fontWeight: 800, fontSize: r * 0.62, lineHeight: 1.3, whiteSpace: "nowrap", color: "#ff4b3a", WebkitTextStroke: `16px ${INK}`, paintOrder: "stroke fill" }}>{children}</div>
    </div>
  );
};
