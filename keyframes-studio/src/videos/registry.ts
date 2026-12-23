// Every video is registered here. `npm run new <slug>` appends to this list.
import type { VideoDef } from "../components/VoiceVideo";
import { video as touchscreen } from "./touchscreen/Video";
import { video as paperDemo } from "./paper-demo/Video";

export const videos: VideoDef[] = [
  touchscreen,
  paperDemo,
];
