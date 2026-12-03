#!/usr/bin/env bash
# One-time setup of the Instagram editing toolkit on a Mac.
set -euo pipefail
command -v brew >/dev/null || { echo "Install Homebrew first: https://brew.sh"; exit 1; }
brew install ffmpeg yt-dlp whisper-cpp node python@3.13
mkdir -p tools/models
[ -f tools/models/ggml-base.en.bin ] || curl -L -o tools/models/ggml-base.en.bin \
  https://huggingface.co/ggerganov/whisper.cpp/resolve/main/ggml-base.en.bin
python3 -m venv tools/venv && tools/venv/bin/pip install -q kokoro-onnx soundfile
(cd studio && npm install)
echo "Done. Test: (cd studio && npx remotion studio src/index.ts)"
