# QUICKSTART: read this first (keeps usage low)
Read ONLY this file, the last ~25 lines of learnings.md, and the newest episode in longform/. Open LONGFORM.md or explain.py only for a specific question.

## Each video
1. **Numbers** (Windsor get_data with `_save_result_to_file: true`), then `python3 make.py curve EP FILE`. Never print a full curve into the chat.
2. **Topic check**: 1-2 searches for recent videos in the niche that beat their own channel's usual views. One-sentence test.
3. **Clicks first**: write 5 plain titles and pick 1 BEFORE the script. Thumbnail: one huge subject, 2-4 words that don't repeat the title, checked at 168x95. If the title and picture aren't strong, change the topic.
4. **Research**: at most 8 searches, all in one batch.
5. **Write** `longform/NAME.py` by copying the newest episode. New drawings go in one cast file; one look at the cast sheet.
6. `make.py prep NAME`: read /tmp/sheet.jpg once, fix everything in one edit, preview only the changed shots.
7. `make.py render NAME 1`, `render NAME 2`, `finish NAME`: read /tmp/final.jpg once. Render once.
8. Save, send mp4 + thumbnail + copy card. Post only when the owner says so.

## Pacing rules (from real curves)
Hook of 1-3 short lines, first item by 8-10 s, no set-up talk. 20-25 s per item, best fact first, no trailing trivia. A change of pattern around halfway. Hide the last item. One idea per shot.

## Tone (owner, 25 Dec 2026)
Cheeky PG. **No violence**, gore, swearing, real victims or drugs. Pain is Mo's, cartoonish and funny.

## Learning loop
Change ONE thing per video, write it in history.md, compare 30 s retention, average view and clicks after 3 days, keep or drop it in learnings.md. Targets: 60% at 30 s, 3:00 average, 3% clicks (ask the owner for a Studio screenshot; Windsor can't read clicks).
Hook leak so far (lost by 30 s): Folklore 73%, Deep Sea 44%.

## Limits
Windsor: 1 upload a day. Related video, pinned comments and tappable description links are locked until the owner has advanced features, so no new Shorts yet. At most 3 long videos a week.

## Fresh chat
Start each video in a NEW chat (long chats cost more every message). Clone the repo to /home/claude/monster-roulette, then run `bash longform/setup.sh`.

## Voice test (26 Dec 2026, waiting for the owner's pick by ear)
1 = Kokoro am_fenrir (current). 2 = Chatterbox (MIT, exaggeration .7, cfg_weight .35; ~8x real time on 2 cores, so do it in chunks; needs a venv with setuptools<81). 3 = Pocket TTS stuart_bell (CC0). 4 = Pocket TTS alba (CC BY 4.0, credit needed). 5 = Pocket TTS george (VCTK, CC BY 4.0, credit needed). Pocket TTS runs about 2x faster than real time and needs tokenizers<0.23. Never use the expresso or ears voices (non-commercial).
