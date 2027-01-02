// Every video is registered here. `npm run new <slug>` appends to this list.
import type { VideoDef } from "../components/VoiceVideo";
import { video as touchscreen } from "./touchscreen/Video";
import { video as touchscreenAr } from "./touchscreen-ar/Video";
import { video as dronePropellers } from "./drone-propellers/Video";
import { video as wirelessMic } from "./wireless-mic/Video";
import { video as djiStory } from "./dji-story/Video";
import { videoRami, videoShami } from "./drone-3d/Video";
import { video as marsHelicopter } from "./mars-helicopter/Video";
import { video as chargerBrick } from "./charger-brick/Video";
import { video as powerBank } from "./power-bank/Video";
import { video as airpods } from "./airpods/Video";
import { video as ipadMini } from "./ipad-mini/Video";
import { video as ipadMiniHost } from "./ipad-mini-host/Video";

export const videos: VideoDef[] = [
  touchscreen,
  touchscreenAr,
  dronePropellers,
  wirelessMic,
  djiStory,
  videoShami,
  videoRami,
  marsHelicopter,
  chargerBrick,
  powerBank,
  airpods,
  ipadMini,
  ipadMiniHost,
];
