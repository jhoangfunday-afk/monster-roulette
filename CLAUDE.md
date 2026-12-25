# Monster Roulette — automatic video run

> **UPDATE 22 Dec 2026 (owner): daily Shorts are STOPPED and the old Shorts are private on YouTube. The channel now makes long-form explainers as "Mo Knows Weird": start with `QUICKSTART.md` (short), and use `LONGFORM.md` for detail. The Shorts guide below is kept for reference only; don't make or post a Short unless the owner asks.**

Each scheduled run makes ONE new video, checks it, posts it where possible, and sends it to the owner.
The channel is **Monster Roulette** (TikTok @Monsteroulette). The videos are silent horror-comedy Shorts drawn in code (2D flat vector, 1080×1920 drawn, 720×1280 output, 30 fps).

## Steps
0. **Learn from the numbers first.** With the Windsor.ai connector, read the last 30 days of per-video stats: TikTok (`tiktok_organic`: video_caption, video_create_datetime, video_views, video_average_time_watched, video_full_watched_rate, video_likes) and, if a `youtube` account is connected (get_connectors), the YouTube per-video views, average view duration/percentage and likes (check get_fields for exact names). Write what works and what doesn't (which matchups, hooks and moments keep people watching) as short dated bullets in `learnings.md`, and apply those lessons to this video. Read `learnings.md` every run.
   **Sequels:** if any video has 2,000+ views on either platform and history.md shows no sequel for it yet, this run makes "Part 2" of that video instead of a new matchup (Part 3 if Part 2 also passes 2,000). A part that will be followed by another part ends on a twist; the final part ends calm. Mark it in history.md.
1. Read `history.md` (last matchups). Spin: `cd engine && python3 wheel.py 1 <recent hunters> <recent saviours>` (avoid the last 5 of each). Same place as last video? Pick another from allotment/river/coast/bedroom/street.
2. Copy the newest `engine/story*.py` (e.g. storyS.py = Mothman vs Sock Gremlin, bedroom) as `engine/storyT.py` (next letter) and write the new story: LINES, SHOTS, scene(), overlay(), SFX, HP, intro cards (REDS/BLUES, RT/BT, rarities).
3. `python3 build.py storyT sheet` and LOOK at `q_storyT.jpg`. Fix every problem before rendering.
4. Render in calls of ≤700 frames: `python3 build.py storyT render 0 700`, `700 1400`, … up to the frame count. Also `python3 build.py storyT audio`.
5. `python3 build.py storyT final "Hunter vs Saviour"` → `videos/Hunter vs Saviour.mp4`. LOOK at `check_storyT.jpg`. Loudness must be about -16 LUFS, peak ≤ -2 dBFS. Re-render any bad chunk.
6. Commit and push `engine/storyT.py`, `history.md` (append the matchup) and the mp4 in `videos/`.
7. YouTube: upload with the Windsor.ai connector `youtube_upload_video` using the raw GitHub link of the mp4 (https://raw.githubusercontent.com/<owner>/monster-roulette/main/videos/<file>.mp4, URL-encode spaces), privacy public, made_for_kids false. TikTok cannot be auto-posted (it only accepts verified domains).
8. Send the mp4 to the owner (SendUserFile) and send a copy card (message_compose, kind "other") with TikTok / YouTube Shorts / Instagram tabs. Use a push notification. Never say you heard the audio — you can't; tell them the measured loudness.

## Audience and retention: the main goal
Getting viewers and keeping them watching is the most important thing. Every run must actively learn and improve on it:
- **Test one thing per video.** Pick ONE retention experiment (e.g. a different hook question, teaser shot, faster intro, a mid-video "wait for it" cliffhanger, a looping ending) and write it in history.md next to the video. In step 0, compare each video's average watch time, full-watch rate, views and likes against its experiment, and record in learnings.md what worked. Keep winners as rules and drop losers.
- **First 1 second:** movement, a monster's face or a hit, plus a big question in the caption. No slow fades, no logos, no empty frames.
- **Every 2–3 seconds** something changes: a new shot, zoom, hit, sticker or reaction. No still moments.
- **Open loops:** tease that a surprise is coming ("Keep watching. This won't end how anyone thinks.") and pay it off near the end. NEVER point at, name, highlight or arrow the object or person that solves it (owner feedback: "Remember that scarf" gave the ending away). Same for post captions: no hints about the solution.
- **Loop the ending:** the last frame should flow back into the first, so replays count.
- **Comments bring reach:** end the post captions with a question viewers want to answer (e.g. "Who should the wheel pick next?"). Use 3–5 relevant hashtags.
- **Series:** sequels of 2k+ videos (see step 0) and recurring fan-favourite characters build a following.
- **Posting times:** runs start ~1 h before peak UK viewing so videos land at peak: weekdays ~12:00 (lunch), ~17:00 (after school/work), ~20:00 (evening); weekends ~10:00, ~15:00, ~20:00. Write the exact post time and day next to each video in history.md. In step 0, compare views/watch time by time of day and weekday; when the data clearly shows better slots, write it in learnings.md and tell the owner in one line which times to switch to (don't change the schedule yourself).
- Keep these rules up to date in this file whenever the data proves something new.

## Story rules (must follow every time)
- **Subtitles always in ONE place** (owner request): every caption, intro and story, wide shots, close-ups and inserts, sits at the same spot, y=1420 (eng7 does this). Never move captions to the top or bottom for a shot; keep important art clear of that line instead.
- **Hook / retention (most important):** viewers were leaving at ~8 s, during the wheel intro. Open with a 1–2 s teaser flash of the biggest fight moment plus a big on-screen question (e.g. "Can a SOCK beat Mothman?"), then a FAST dual-wheel intro (~5 s total, both wheels spinning quickly), then straight into the story. Keep the full 90–110 s length; make every few seconds change something (new shot, hit, sticker, reaction).
- Wheel chances: 25% fair 1v1, 25% strong loss, 25% strong win, 25% unknown saviour (Mum/Dad/Grandad/Timmy the Cat). Don't repeat recent hunters/saviours.
- Always include the kid who needs saving as a normal character (no "YOU" label). Captions say "the kid".
- Standalone story: calm, relieving ending, NO twist. Always one surprise, but never a "PLOT TWIST" label.
- Original/folklore characters only. No trademarked characters, no real people/streamers.
- No swearing. Captions simple, descriptive, easy to follow; they show the exact story text. Never duplicate a word on screen (comic stickers only for sounds the caption doesn't say).
- Safe areas: nothing important in the top 260 px, below y≈1480, or right of x≈930 (low). Dual-wheel intro uses dualwheel.py constants BCY/RCY/BLAB/RLAB — don't move it up.
- Characters face each other and turn; use rigs (rig.py) on limbed characters.
- Fights are long and impactful: charge-ups, hit-stop, slow-mo, shockwaves, cracks, debris, knockback trails, combos, health bars, move pills.
- Reference style: dual-wheel intro, close-up reveals, reaction shots, inserts, stickers, Anton captions, detailed backgrounds, time-card hook.
- Special events when the wheel allows: Calamity (1v5, broken wheel, alarm, SYSTEM FAILURE, "! CALAMITY EVENT !"), Unranked saviour (confusing ??? reveal). Rarity effects scale common → godly.
- Zoomed shots: keep fy ≥ 0.62 so characters never touch the bottom 40 rows (safe_shift stretches them).

## Post captions
- No rarities in post captions. YouTube Shorts title ≤ 98 characters, no hashtags in the title (tags go in the description).

## Tech notes
2 CPU cores, 8 GB RAM. Foreground commands stop after ~10 min, so render in chunks. Background jobs die when the reply ends. `pip install --break-system-packages pillow numpy scipy` if missing; ffmpeg needed. Fonts are in `fonts/`.
