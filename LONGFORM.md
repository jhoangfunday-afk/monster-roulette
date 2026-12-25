# Mo Knows Weird — long-form run (replaces the daily Shorts since 22 Dec 2026)
The channel is being renamed from Monster Roulette to **Mo Knows Weird**. Each run makes ONE new "Every ___ Explained" video (6–9 min, 1920×1080, 30 fps), hosted by Mo, the purple monster in `longform/vec.py`. Goal: people click, and people stay.

## Setup (fresh machine)
`pip install --break-system-packages cairocffi kokoro-onnx soundfile faster-whisper opencv-python-headless numpy scipy pillow`; copy `fonts/*.ttf` to `~/.fonts` and run `fc-cache -f` (needs Anton, Poppins Bold, Comic Relief). Voice model into `/home/claude/kok/`: `kokoro-v1.0.onnx` and `voices-v1.0.bin` from https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/ . The owner does NOT want ElevenLabs. Voice: `am_fenrir`, speed 1.09.

## Steps
1. **Learn.** Windsor.ai youtube (account 224188): views, average_view_duration, average_view_percentage, traffic_source, audience_watch_ratio by elapsed_video_time_ratio for each long video. Add dated bullets to `learnings.md` (section "Long-form") and apply them. Say which data is missing instead of guessing.
2. **Topic.** Pick the next one from the list below (or a better one if the data says so); not one in `history.md`. Real, checkable subjects with a creepy/strange edge that suit drawn characters.
3. **Research** every fact with web search; use good sources (museums, NOAA, NASA, universities, journals). Drop anything you can't confirm. Hedge what is uncertain ("probably", "in some species"). Keep the source links for the description.
4. **Script** in a new `longform/<topic>.py`, copying the shape of `deep.py`: SCRIPT = (line, shot function, music mood, options). ~95 short lines, ~1,150 words, plain spoken English, dry humour, family-friendly, no swearing.
5. **Draw** every subject as a jointed puppet like `sea.py` (they must move: blink, bite, inflate). One shot per line. Look at the sheets.
6. `python3 <topic>.py voice` (also prints any mispronounced words: fix by respelling for the voice only), `sheet 0 94 .42`, `sheet 0 94 .97`: LOOK and fix. Then `audio`, `render 0 4` … `render 3 4` (two at a time, each under 10 min), `final 4`. Loudness about -14.5 LUFS. File must be under 95 MB (GitHub/Windsor limit). You can't hear it: never say you did.
7. **Thumbnail** 1280×720 under 2 MB (see `thumb.py`): ONE big subject with a face, one small scared Mo, 2–3 huge words. It must read at 168 px wide.
8. Commit and push the script, video, thumbnail, history.md, learnings.md. Upload with Windsor `youtube_upload_video` (raw GitHub URL, public, made_for_kids false, category 27, one upload a day limit), then `youtube_update_video_thumbnail`. Title: "Every ___ Explained in N Minutes" or a sharper version, ≤ 70 characters. Description: 2-line hook, chapters, sources, a question, 3–5 hashtags.
9. Send the owner the video, thumbnail and a copy card (YouTube tab). Keep the message short: they read on a phone. If posting failed, the first line says "Problem posting:" and what to do. Remind them to add the end screen (last 6 s has a "WATCH NEXT" box) in YouTube Studio.

## Retention rules
- **FIRST ITEM BY 8-10 SECONDS (most important rule, 24 Dec 2026).** Folklore's curve: 100% at 6 s, 77% at 11 s, 45% at 17 s, 32% at 23 s, then flat. People leave during the intro, not during the monsters. So: one hook line (2-3 s), at most two more short lines, then straight into item one. No "there are ten on this list", no board of ten tiles, no "I'm Mo", no teaser for the last item before item one; put those (short) between items 1 and 3 if they are needed at all. Check with `F.L[HUD0]` after `voice`: it must be under 10.
- **Structure is a journey** that gets more extreme (depth, size, danger, time) with a visible progress bar and the final stop kept secret until the end.
- A new shot every 3–6 s; every number, name or twist gets a pop-up on the spoken word.
- Each item: normal look → strange fact → how it works → joke or twist. 30–45 s each, no filler.
- Subtitles always in ONE place (y=1000). Mo reacts every ~60 s.
- Don't give the ending away in the title, thumbnail or intro. End by pointing at one specific next video.

## Topics
Every Deadly Plant · Every Planet That Would Kill You · Every Prehistoric Monster · Every Cryptid People Still Look For · Every Animal With a Superpower · Every Phobia · Every Way the Universe Could End · Every Strange Sleep Disorder · Every Living Fossil
No real private people, no trademarked characters.

## Reusing the engine
`longform/parasites.py` is the best template: it sets its own CASTS, STOPS, LAB (label under the name), DIVE (transition), NUM (numbers in subtitles) and SAY (respellings for the voice), plus `place` backgrounds. Run `python3 smoke.py <module>` before the sheets: it tests every shot for errors. Give each episode its own LF_OUT folder.

## Added 23 Dec 2026
- Gary the garden gnome (space.py `gary`) is a recurring character: his face never changes, and each stop ends with a verdict stamp.
- Set `REVEAL` (first line index after the last stop is revealed) and `MLAB`, so the name chip shows ??? until then.
- Never darken a character's whole face with soot: use red-hot glow and a hat on fire.
- YouTube chapter titles must not name the last stop either.

## The formula (owner's lesson, 23 Dec 2026): follow it in EVERY video
Bad hook = people scroll. Good hook = views. Good hook + STORY = watch time. Good hook + story + CALL TO ACTION = followers.
- **Hook:** open in the middle of the danger (first words name the threat), not with a list of facts. No empty frames in the first 30 s.
- **Story:** one character wants one thing, with a limit that counts down (ten jumps left), a near miss at every stop, a lowest point just before the last stop, and a payoff that uses something planted early (Gary's hat). The facts are what stands in the way.
- **Call to action:** ask people to subscribe inside the story, never as a break from it: once around 40% (a joke, under 8 s) and once at the end, tied to a reason to come back (an open thread for the next video). Never in the first 30 s.
- Best template now: `longform/prehistoric.py` + `beasts.py`. Next story thread: Mo left the time machine's door open and the T. rex is getting out.
- A silhouette can spoil the last stop: use a shapeless shadow instead.

## Thumbnails and titles (from 1.8% click-through, 23 Dec 2026)
- One huge subject, one weird TRUE fact, 2-4 words a stranger understands (no "Gary", no in-jokes), bright background. Templates: `longform/thumbs_v2.py`, `thumb_prehist2.py`.
- Always check at 168x95 px next to the last few thumbnails. Never use a grid of small pictures.
- Never exaggerate an animal's size or hint at the last stop.
- Titles: curiosity plus "real" or a first-person story; not "Every X Explained in 7 Minutes".

## Owner feedback, 24 Dec 2026 (rules)
- **Plain titles, simple ideas.** The owner found the T. rex sequel's title and idea confusing. Default format is the *explained list*: a countdown of real things, one idea per shot. No time machines, running plots or in-jokes that need another video.
- A stranger should know what the video is from the title alone, e.g. "The 10 Deadliest Animals, Explained".
- Countdown template: `deadliest.py` + `killers.py` (own DIVE card with the rank, `HIDE` for extra hidden stops, `qm` for hidden board tiles).
- Gary is seasoning: a few short gags, never the story.

## Shorts that lead to a long video (test from 24 Dec 2026; only when the owner asks)
`longform/vert.py` = vertical 1080x1920 version of the engine (captions y=1420, CTA card with the real thumbnail). Templates: `short_snail.py`, `short_cricket.py`: `voice`, `render 0 1`, `audio`, `final 1`. 20-30 s, one story from the long video, ends on a question only the long video answers; never give away the long video's last stop. The owner must set "Related video" in Studio.

## Direction from 25 Dec 2026 (agreed with the owner in chat)
- Next THREE long videos use the "What it feels like" angle, then judge by clicks and watch time. Mon 28 Dec: **"What the 10 Most Painful Stings Feel Like"** (replaces "10 Most Venomous Animals"). Mo gets stung, each one worse, the worst last. No plot. Owner found "true animal stories" and "Mo's own stories" confusing; keep weird history and "could you survive" as spares.
- One-sentence test: if the idea can't be explained to a friend in one sentence, don't make it.
- Tone: owner is fine with less family-friendly, but wants all ages to watch. So "cheeky PG": dark jokes, big cartoon pain on Mo (swelling, screaming, regret), gross facts. Still no gore, swearing, real victims, drugs or self-harm.
