import React from "react";
import { AbsoluteFill, OffthreadVideo, interpolate, staticFile, useCurrentFrame } from "remotion";

// Full-screen Blender shot (made with blender/render.py). It starts with its
// scene and holds its last frame if the scene is a little longer.
export const Clip3D: React.FC<{ src: string }> = ({ src }) => {
  const frame = useCurrentFrame();
  return (
    <AbsoluteFill>
      <OffthreadVideo muted src={staticFile(src)} style={{ width: "100%", height: "100%", objectFit: "cover" }} />
      {/* A flash of light on the cut, and a dark top so captions stay readable. */}
      <AbsoluteFill style={{ background: "linear-gradient(rgba(4,6,12,0.75) 0%, rgba(4,6,12,0.35) 24%, transparent 36%)" }} />
      <AbsoluteFill style={{ background: "#dfe8ff", opacity: interpolate(frame, [0, 7], [0.16, 0], { extrapolateRight: "clamp" }) }} />
    </AbsoluteFill>
  );
};
