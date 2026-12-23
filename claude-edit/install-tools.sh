#!/bin/bash
# Installs the video tools and Claude skills from the "15 repos" list, for this user.
# Every repo is pinned to the commit that was checked. Existing skills are never overwritten.
set -uo pipefail
TOOLS="$HOME/claude-tools"; SKILLS="$HOME/.claude/skills"
mkdir -p "$TOOLS" "$SKILLS"
FAILED=()

get() { # owner/repo commit
  local dir="$TOOLS/${1/\//__}"
  if [ "$(git -C "$dir" rev-parse HEAD 2>/dev/null)" = "$2" ]; then echo "ok        $1"; return 0; fi
  if [ -e "$dir" ]; then echo "exists    $1 (other version, left as is)"; return 0; fi
  if git init -q "$dir" && git -C "$dir" fetch -q --depth 1 "https://github.com/$1.git" "$2" \
     && git -C "$dir" checkout -q FETCH_HEAD; then echo "installed $1"
  else rm -rf "$dir"; FAILED+=("$1"); return 1; fi
}
link() { # skill-name path
  if [ ! -f "$TOOLS/$2/SKILL.md" ]; then FAILED+=("skill $1")
  elif [ -L "$SKILLS/$1" ] || [ -e "$SKILLS/$1" ]; then echo "  already there: $1"
  else ln -s "$TOOLS/$2" "$SKILLS/$1" && echo "  skill: $1"; fi
}

for p in ffmpeg yt-dlp openai-whisper; do
  c=$p; [ $p = openai-whisper ] && c=whisper
  if command -v $c >/dev/null; then echo "ok        $p"
  elif command -v brew >/dev/null; then brew install $p || FAILED+=("$p")
  else FAILED+=("$p (run setup-mac.sh first)"); fi
done

get kajisho5/ffmpeg-skill 6e452fe4f3f1d15787a02c061e4a7736bf1fa2b6 && link ffmpeg-skill kajisho5__ffmpeg-skill
get ychoi-kr/claude-ffmpeg-skill b88cb5ce08337ab55c66c67674100b8de29cf232 && link ffmpeg-usage ychoi-kr__claude-ffmpeg-skill
get kurbaitaev/ghost-editor daff16f62155f4d21877700dcc69c5b0bfb5a48f && link ghost-editor kurbaitaev__ghost-editor
get AgriciDaniel/claude-shorts a369fad9d84287edbb8fa3ab515f268e770f683b && link shorts AgriciDaniel__claude-shorts
get mattypark/Motion-graphics-skill 5db5896235cb2894dab70a94e89d004dfc28d444 && link motion-video-director mattypark__Motion-graphics-skill/skills/motion-video-director
for r in "cloudai-x/threejs-skills 9dd1234d3a3bbc23be6d0d46bce63c2962b940c6" "iart-ai/motion-skills eaa73411fc299ef205c89ada88f0d74f018378d1" "Barty-Bart/motion-graphics 3d83d987d658601d8a1269eb691622bdcd427335"; do
  set -- $r
  get "$1" "$2" && for s in "$TOOLS/${1/\//__}"/skills/*/; do
    n=$(basename "$s"); link "$n" "${1/\//__}/skills/$n"
  done
done
get zhuyansen/awesome-claude-video-skills 85c89752c435d43c2a634bc458dbc36d044a69a1   # a reading list, nothing to run

# Not installed: MotionClone needs an NVIDIA graphics card (both repos in the list are the same code);
# impertio-studio/threejs-claude-skill-package is no longer on GitHub.
if [ ${#FAILED[@]} -gt 0 ]; then printf '\nFAILED: %s' "${FAILED[@]}"; echo; exit 1; fi
echo; echo "Done. Restart claude to see the new skills."
