import React from "react";
import { AbsoluteFill, Audio, Sequence, staticFile, useCurrentFrame } from "remotion";
import { Captions } from "./Captions";
import { Background } from "./Motion";
import { placeScenes, totalFramesFor, type SceneSpec, type VoiceTrack } from "../lib/words";

export type VideoDef = {
  id: string; // composition id, e.g. "touchscreen"
  slug: string; // folder name in src/videos and public/
  track: VoiceTrack;
  scenes: SceneSpec<any>[];
  keywords?: string[]; // words that get the highlight box in captions
  effects?: string; // sound design made with sound/mix.py, in public/<slug>/
  comic?: Record<string, "up" | "low" | number>; // comic captions, and where they sit in each scene
  clean?: Record<string, "dark" | "light" | "mint">; // plain captions, letter color per scene ("light" when not listed)
  host?: React.FC<{ track: VoiceTrack }>; // a presenter in front of the scenes, behind the captions
  transitionSound?: string; // file in public/, played quietly on each scene change
};

export const VoiceVideo: React.FC<{ def: VideoDef }> = ({ def }) => {
  const total = totalFramesFor(def.track);
  const placed = placeScenes(def.track, def.scenes, total);
  const frame = useCurrentFrame();
  const now = placed.filter((s) => frame >= s.from).at(-1)!.id;
  return (
    <AbsoluteFill>
      <Background />
      {placed.map((s) => {
        const C = s.component;
        return (
          <Sequence key={s.id} name={s.id} from={s.from} durationInFrames={s.durationInFrames}>
            <C {...(s.props ?? {})} track={def.track} sceneStart={s.from} />
          </Sequence>
        );
      })}
      {def.host ? <def.host track={def.track} /> : null}
      <Captions
        track={def.track}
        keywords={def.keywords}
        {...(def.comic ? { comic: true, top: typeof def.comic[now] === "number" ? def.comic[now] : def.comic[now] === "up" ? 215 : 1450 } : {})}
        {...(def.clean ? { clean: def.clean[now] ?? "light", top: 230 } : {})}
      />
      {def.transitionSound
        ? placed.slice(1).map((s) => (
            <Sequence key={`sfx-${s.id}`} name={`sfx-${s.id}`} from={Math.max(0, s.from - 10)}>
              <Audio src={staticFile(def.transitionSound!)} volume={0.1} />
            </Sequence>
          ))
        : null}
      {def.effects ? <Audio src={staticFile(`${def.slug}/${def.effects}`)} /> : null}
      {def.track.audio ? <Audio src={staticFile(`${def.slug}/${def.track.audio}`)} /> : null}
    </AbsoluteFill>
  );
};
