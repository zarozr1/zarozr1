#!/bin/bash
# Installs everything claude-edit needs on a Mac. Safe to run again.
set -euo pipefail
cd "$(dirname "$0")"
say() { printf '\n\033[1m%s\033[0m\n' "$1"; }

[ "$(uname)" = Darwin ] || { echo "This script is for macOS."; exit 1; }
if ! command -v brew >/dev/null; then
  for b in /opt/homebrew/bin/brew /usr/local/bin/brew; do [ -x "$b" ] && eval "$("$b" shellenv)"; done
fi
if ! command -v brew >/dev/null; then
  say "Installing Homebrew (asks for your Mac password)"
  /bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"
  for b in /opt/homebrew/bin/brew /usr/local/bin/brew; do [ -x "$b" ] && eval "$("$b" shellenv)"; done
fi

say "FFmpeg, yt-dlp, Python"
command -v ffmpeg >/dev/null || brew install ffmpeg
command -v yt-dlp >/dev/null || brew install yt-dlp
[ -x "$(brew --prefix)/bin/python3.12" ] || brew install python@3.12
if ! node -e 'const [a,b]=process.versions.node.split(".").map(Number);process.exit(a>22||(a==22&&b>=19)?0:1)' 2>/dev/null; then
  say "Node.js"
  brew install node || brew upgrade node
fi

say "Whisper"
[ -x .venv/bin/python ] || "$(brew --prefix)/bin/python3.12" -m venv .venv
.venv/bin/pip install -q -r requirements.txt
echo "Downloading the speech model (about 480 MB, once)"
.venv/bin/python -c 'from faster_whisper import WhisperModel; WhisperModel("small", compute_type="int8")'

say "HyperFrames"
export HYPERFRAMES_NO_TELEMETRY=1
npm install --no-audit --no-fund
npx hyperframes browser ensure

command -v claude >/dev/null || { say "Claude Code"; npm install -g @anthropic-ai/claude-code; }

say "Check"
ffmpeg -version | head -1
echo "yt-dlp $(yt-dlp --version)"
.venv/bin/python tools/edit.py --help >/dev/null && echo "claude-edit OK"
say "Done. Put a video in raw/, run: claude   then type: /claude-edit raw/your-video.mp4"
