#!/bin/bash
# Gets a fresh workspace ready to make a long video. Expects the repo at /home/claude/monster-roulette.
set -e
pip install -q --break-system-packages cairocffi opencv-python-headless numpy scipy pillow soundfile faster-whisper kokoro-onnx
command -v ffmpeg >/dev/null || { apt-get update -qq && apt-get install -y -qq ffmpeg; }
mkdir -p /home/claude/kok && cd /home/claude/kok
B=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
for f in kokoro-v1.0.onnx voices-v1.0.bin; do [ -s "$f" ] || curl -fsSL -o "$f" "$B/$f"; done
ls -l /home/claude/kok
