#!/usr/bin/env bash
# Removes the background from a photo so it can be used as a collage prop.
# Usage: npm run cutout <photo> <slug>/<name>.png
# Needs uv (https://docs.astral.sh/uv). First run downloads the model (~170 MB).
# isnet-general-use on purpose: rembg's default (BRIA) is 1 GB and non-commercial.
set -euo pipefail
in="${1:?Usage: npm run cutout <photo> <slug>/<name>.png}"
name="${2:?Usage: npm run cutout <photo> <slug>/<name>.png}"
root="$(cd "$(dirname "$0")/.." && pwd)"
out="$root/public/$name"
command -v uvx >/dev/null || { echo "Install uv first (macOS: brew install uv)"; exit 1; }
mkdir -p "$(dirname "$out")"
uvx --python 3.12 --from "rembg[cli,cpu]" rembg i -m isnet-general-use "$in" "$out"
echo "Saved public/$name  ->  <Cutout src=\"$name\" ... />"
