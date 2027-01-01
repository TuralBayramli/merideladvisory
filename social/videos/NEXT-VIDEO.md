# Making the next video

The steps for one run of the daily video job (09:20 Warsaw time, weekends included). One video a day, in Azerbaijani and English.

## Before you start

1. If every slot of the next 8 days already has a finished video in `QUEUE.md`, stop without a message.
2. Set up the workspace if it is new: clone `TuralBayramli/merideladvisory` (push access), then `npm ci`, `python3 social/video/build_fonts.py`, `sh social/setup-rtk.sh`. If Python has no `playwright`, install the version that `node -e "console.log(require('playwright/package.json').version)"` prints, with `pip install playwright==VERSION` (no browser download). The library script works in `/home/claude/library`: if it is missing, create `/home/claude/library/videos` and copy `index.html` and `videos.json` from `social/library/` into `/home/claude/library`.
3. Read "Videos", "Made for Instagram's ranking" and "True stories" in `social/BRAND.md`, and nothing else that isn't needed. Keep output short.
4. The topic is the first row of "Still to make" in `QUEUE.md`. Check that the article to link exists.

## A true story (Monday, Wednesday, Friday, Sunday), in 3D

1. Check the facts in at least two reliable reports and list them in the voice script. Leave out what is disputed. No real logos, mascots or packaging, and no names of logistics companies.
2. Write the two scripts in `social/voice/`, with `rubber-ducks-en.txt` and `rubber-ducks-az.txt` as the model: `gemini:Charon`, 4 short paragraphs each, 25 to 40 seconds in all, starting with the hook (the older scripts are longer: copy their format, not their length). Push one, wait for its voiceover run to finish, then push the other.
3. The closing clip `p05.wav` ("Meridel Advisory.") is copied from `social/audio/kfc-chicken-az/gemini-Charon/`, added to `texts.json` and to the script, and committed with [skip ci].
4. Copy `social/video/story3d/build_ducks.py` and write new shots with `kit.js`. `build_flat.py` and `flat_shots.js` (story 4) are a second example, on land: road, truck, car, person, cartons. Add new models to the kit when the story needs them.
5. `time_to_voice.py`, then `story/check.py` (one small check sheet per language; look at it).
6. `render.py video PAGE OUT.mp4 AUDIODIR --trim --lead 0.2 --gap 0.1 --hold 1.4 --max-pause 0.4`, in the background, both languages side by side (about 18 minutes).
7. `story/sfx.py`, then `add_music.py ... social/music/digital.mp3 ... --under-voice`.
8. 3D files come out at about 40 MB. Encode once more with `-c:v libx264 -b:v 3800k -maxrate 6000k -bufsize 9000k -c:a copy`, so each file is under 32 MB.

### Real filmed clips instead of 3D

Tural prefers realistic videos to cartoon ones (29 and 30 December 2026) and approved Target in Canada, made from real clips (31 December 2026). Use this when free clips show the story well; otherwise stay with 3D. The files are in `social/video/blender/`.

1. Find clips: read Pexels video search pages, then take each clip from `videos.pexels.com` (free for commercial use). No other company's logo, no recognisable person shown as an employee of the company in the story, and only clips that match the sentence.
2. Copy `story_target2.py`: `CLIPS` (which clip, from which second, crop) and `TEXT` (cuts, headlines and captions, placed by the words of the voice). `stock.py STORY SRCDIR CLIPDIR` cuts the clips.
3. `compose.py STORY LANG WORKDIR --shots CLIPDIR --voice VOICEDIR --script SCRIPT --check` makes one check sheet; without `--check` it makes the video (about 5 minutes for both languages side by side). It needs Python with `playwright`, `opencv-python-headless` and `numpy`.
   `story_fries.py` (cut with `montage.py`, no 3D) is the shortest example: whole sentences of an old recording kept, reordered and not sped up. Pexels search pages block scripts: search the web with the results limited to pexels.com (`allowed_domains`; `site:` in the query does not work), then take the file from `videos.pexels.com`. The file is mostly `video-files/ID/ID-uhd_2560_1440_25fps.mp4` (or hd_1920_1080, 24 or 30 fps); for newer clips (numbers over 26 million) open the clip's page with WebFetch and ask for the `videos.pexels.com` address in its "Edit in Canva" link. Check every clip for readable names (a patient's name was on one X-ray clip). `story_kodak.py` and `kodak_shots.py` are the example with a new recording and a drawn map. `story_fly.py` and `fly_shots.py` are the example with drawn price counters and price tags in the headlines.
4. `add_music.py WORKDIR social/music/digital.mp3 OUT.mp4 --under-voice`. No beeps, clicks or tape sounds: Tural found the first version hard on the ear. `voice_cut.py` softens a recorded voice with the filter in `SOFT`, and can drop sentences.
5. When no clip exists for a scene (the inside of a truck, a table losing its legs), mix in realistic 3D: `flat.py` has the IKEA scenes, `story_flat.py` the cut, and `montage.py STORY LANG WORKDIR --clips DIR --shots DIR` joins clips, 3D and a shortened recorded voice. Rendering 24 seconds of 3D took about an hour on GitHub. Such a video needs Instagram's AI label.

## A knowledge video (Tuesday, Thursday)

Drawn the same way as `social/video/freight-audit-en.html`, matching its article on the site, but with the opening, length, pace and ending from "Made for Instagram's ranking": no title card, and start from an everyday example. Check with `stills.py`; music `elegant.mp3` with `--under-voice`. Example figures are labelled as examples. One data video every other week.

## When it is finished

1. Save as `social/videos/<date>-<slug>-az.mp4` and `-en.mp4`.
2. `QUEUE.md`: a section in date order with three texts (Azerbaijani Instagram, English Instagram, LinkedIn), as in the rubber ducks section; take the row out of "Still to make".
3. `CONTENT-LOG.md`: one row.
4. Video library: `python3 social/library/add_to_library.py ID DATE "TITLE" AZ EN "QUEUE HEADING"`, then update the private library page (artifact b337d4d2-0a39-423c-990e-25074bb68ed1; at most 64 MB a save, so one language at a time if needed). The whole page holds at most 256 MB, and on 28 December 2026 about 85 MB were left: put smaller copies there (`-b:v 1600k`, about 15 MB each; save them in `social/out/`, because files outside the repo folder can't be sent). When it is full, make the older big videos there smaller too (Tural's OK, 28 December 2026); don't delete any without asking him.
5. Team room notes: see "Videos" in `BRAND.md`.
6. Commit with [skip ci] and push. Then schedule both versions on Instagram through Buffer, as Part A of the task says, and send Tural both videos with one short message that names the day and time they go out.
7. If "Still to make" has fewer than 4 rows, add the next topics and tell Tural in one line.

The free Gemini voice allows about 10 lines a day and resets at 09:00 Warsaw time. A story needs 8, so there is room for one video a day.
