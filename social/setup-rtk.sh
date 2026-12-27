#!/bin/sh
# Installs rtk (https://github.com/rtk-ai/rtk, Apache-2.0 edition, pinned), which shortens command output.
# Added at Tural's request, 27 December 2026. Run from the repo root: sh social/setup-rtk.sh
# No automatic hook on purpose: it approves the commands it rewrites. Call rtk by name where it helps:
#   rtk git log, rtk ls, rtk gh run list          shorter lists
#   rtk read -l aggressive FILE.py                outline of a script (function names only)
# It does not shorten Markdown or .js files: read those in parts, with grep -n and sed -n.
set -e
V=v1.4.0; F=rtk-oss-x86_64-unknown-linux-musl.tar.gz; D="$(mktemp -d)"; cd "$D"
curl -fsSLO "https://github.com/rtk-ai/rtk/releases/download/$V/$F"
curl -fsSL "https://github.com/rtk-ai/rtk/releases/download/$V/checksums.txt" | grep " $F\$" | sha256sum -c -
mkdir -p "$HOME/.local/bin" && tar -xzf "$F" -C "$HOME/.local/bin" rtk && "$HOME/.local/bin/rtk" --version
