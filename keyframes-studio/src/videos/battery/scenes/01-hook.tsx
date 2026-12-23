import React from "react";
import { Cutout, PaperLine, PaperScene, Sfx } from "../../../components/Paper";
import { Phone } from "../../../components/PaperProps";
import type { SceneProps } from "../../../lib/words";

export const Hook: React.FC<SceneProps> = ({ track, sceneStart }) => (
  <PaperScene enter="none">
    <Cutout x={540} y={1180} width={360} rotate={5}><Phone /></Cutout>
    <PaperLine track={track} sceneStart={sceneStart} hero={track.words[0].word} />
    <Sfx name="pop" />
  </PaperScene>
);
