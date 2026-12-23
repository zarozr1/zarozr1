import React from "react";
import { Cutout, PaperLine, PaperScene, Sfx } from "../../../components/Paper";
import { Phone } from "../../../components/PaperProps";
import { beat, type SceneProps } from "../../../lib/words";

export const Hook: React.FC<SceneProps> = ({ track, sceneStart }) => {
  const b = (w: string) => beat(track, w, sceneStart);
  return (
    <PaperScene enter="none">
      <Cutout at={0} x={540} y={1200} width={330} rotate={6}><Phone /></Cutout>
      <Cutout at={b("الناس")} x={210} y={1290} width={220} rotate={-9} from="left"><Phone /></Cutout>
      <Cutout at={b("بتحكي")} x={860} y={1290} width={220} rotate={12} from="right"><Phone /></Cutout>
      <PaperLine track={track} sceneStart={sceneStart} hero="الذكاء الاصطناعي" heroSize={150} />
      <Sfx name="pop" at={0} /><Sfx name="pop" at={b("الناس")} /><Sfx name="pop" at={b("بتحكي")} />
      <Sfx name="hit" at={b("الذكاء")} />
    </PaperScene>
  );
};
