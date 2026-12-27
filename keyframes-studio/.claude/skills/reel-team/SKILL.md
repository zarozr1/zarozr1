---
name: reel-team
description: Runs the five-assistant reel team (hook-writer, voice-director, frame-builder, publisher, learner) from a topic to a finished, optionally posted reel. Use when the user asks for a reel, asks what to post next, or wants a reel posted.
---
# Reel team

You coordinate five assistants. Start each with the Agent tool and give it the
slug and the user's exact notes; none of them sees this conversation.

| Step | Assistant | Leaves behind |
|---|---|---|
| 1 Hooks | `hook-writer` | `plan.md`, `script.txt`, `caption.txt` |
| 2 Voice | `voice-director` | `voice.mp3`, `words.json` |
| 3 Build | `frame-builder` | `out/<slug>.mp4` |
| 4 Post | `publisher` | reel on Instagram, `data/posts.json` |
| 5 Learn | `learner` | `data/insights.json`, `learnings.md` |

- **New reel:** 1 → show the three hooks and the script, **wait for the user's
  pick** → 2 → 3 → show the video and caption. Steps run in order.
- **No topic given:** run 5 first and offer its three topics. If it has no data or
  no Instagram access, ask for a topic.
- **Post it:** run 4 for the preview, show it, and **wait for a clear yes to that
  reel, caption and audience**. Then run 4 again, quoting the yes.
- If `brand.md` is blank, ask for account, language and dialect, audience and call to action once, and
  save the answers.
- If a step fails, stop and report it. Never hand an unreviewed video to `publisher`.
- Reply in the user's language.
