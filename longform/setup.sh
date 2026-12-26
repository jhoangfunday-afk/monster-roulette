#!/bin/bash
# Gets a fresh workspace ready to make a long video. Expects the repo at /home/claude/monster-roulette.
set -e
pip install -q --break-system-packages cairocffi opencv-python-headless numpy scipy pillow soundfile faster-whisper kokoro-onnx
command -v ffmpeg >/dev/null || { apt-get update -qq && apt-get install -y -qq ffmpeg; }
mkdir -p /home/claude/kok && cd /home/claude/kok
B=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0
for f in kokoro-v1.0.onnx voices-v1.0.bin; do [ -s "$f" ] || curl -fsSL -o "$f" "$B/$f"; done
# Voice 5 (Pocket TTS) lives in its own Python environment
T=${POCKET_DIR:-/home/claude/tts/v1}
[ -x "$T/bin/python" ] || python3 -m venv "$T"
"$T/bin/pip" install -q pocket-tts "tokenizers<0.23" soundfile faster-whisper numpy --extra-index-url https://download.pytorch.org/whl/cpu
"$T/bin/python" -c "import pocket_tts, faster_whisper, soundfile; print('voice 5 ready')"
