import React from "react";
import { AbsoluteFill, Audio, Sequence, staticFile } from "remotion";
import { Captions } from "./Captions";
import { Background } from "./Motion";
import { PaperBackground } from "./Paper";
import { placeScenes, totalFramesFor, type SceneSpec, type VoiceTrack } from "../lib/words";

export type VideoDef = {
  id: string; // composition id, e.g. "touchscreen"
  slug: string; // folder name in src/videos and public/
  track: VoiceTrack;
  scenes: SceneSpec<any>[];
  keywords?: string[]; // words that get the highlight box in captions
  // "dark" (default): captions band on top. "paper": collage look, where each
  // scene draws its own words with <PaperLine>, so the captions band is off.
  look?: "dark" | "paper";
  music?: { file: string; volume?: number }; // path inside public/
};

export const VoiceVideo: React.FC<{ def: VideoDef }> = ({ def }) => {
  const total = totalFramesFor(def.track);
  const placed = placeScenes(def.track, def.scenes, total);
  const isPaper = def.look === "paper";
  return (
    <AbsoluteFill>
      {isPaper ? <PaperBackground /> : <Background />}
      {placed.map((s) => {
        const C = s.component;
        return (
          <Sequence key={s.id} name={s.id} from={s.from} durationInFrames={s.durationInFrames}>
            <C {...(s.props ?? {})} track={def.track} sceneStart={s.from} />
          </Sequence>
        );
      })}
      {isPaper ? null : <Captions track={def.track} keywords={def.keywords} />}
      {def.music ? <Audio src={staticFile(def.music.file)} volume={def.music.volume ?? 0.2} loop /> : null}
      {def.track.audio ? <Audio src={staticFile(`${def.slug}/${def.track.audio}`)} /> : null}
    </AbsoluteFill>
  );
};
