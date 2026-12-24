# Picture posts (carousels)

Learned on 24 Dec 2026 from a post the person sent: instagram.com/p/DhPytOFFz38 (@mhdtube, 10 pictures,
"100 ready prompts for Claude"). It showed 36 likes and 33 comments when read. The comments are probably high because it asks for a
word in the comments; we don't do that. Take the method, never the pictures or the wording.

What works in it:
- **Cover**: one huge number, a four-word title, and the list of contents faintly behind it as proof there is a lot inside.
- **Picture 2** works as a second cover: names the daily annoyance, then shows how to use the post in one before/after.
- **One idea per picture, same layout every time**: number, short name, the prompt in a box, then an example of the answer.
- **The part to change is the only coloured part** of the prompt.
- **The example differs each time** (list, chart, one line), so swiping doesn't get dull.
- **Recap picture** near the end: the one people save.
- Two colours and one font. At most about 30 words in the box.

Ours: `shop-prompts/` in the house colours. `slides.html` holds everything; `node posts/shoot.js posts/<folder>` writes
1080x1350 pictures to `out/`. End on save, send to someone, "Follow for more". No "comment and I'll send it".

In reels: show the finished prompt in a box with the changeable word in the accent colour, then the answer; put a recap of all the
points just before the save line, held long enough to screenshot.

Reading a post: the page `instagram.com/p/<code>/embed/captioned/` opened with curl and held the caption, counts and all picture links.
