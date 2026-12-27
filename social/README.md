# Meridel social content

Before making anything, read [`BRAND.md`](BRAND.md) (voice, audiences, rules, formats) and [`CONTENT-LOG.md`](CONTENT-LOG.md) (what is already published). Add every new post to the log.

## Working with less output

Run `sh social/setup-rtk.sh` once in a new workspace, then use `rtk` for `git log`, `ls`, `gh run list` and script outlines. Read long files in parts, and check one small contact sheet per video.

## Videos

Vertical (1080×1920) animated videos for Instagram Reels and LinkedIn, in the site's colours and fonts. Nothing in this folder is part of the website.

| Folder | What is in it |
|---|---|
| `video/` | One HTML page per video (`xidmet-xerci.html`, `tanitim.html`), the shared animation engine and the render script |
| `voice/` | The Azerbaijani voiceover scripts, one paragraph per scene, and `tts.py` |
| `audio/` | Speech made by the **Make voiceover** workflow, per script and voice |
| `music/` | Background music from Pixabay (see `music/CREDITS.md`), downloaded by the **Fetch music** workflow |

## Making a video with a voice

1. Edit or add a script in `voice/`. Keep one paragraph per scene, separated by a blank line. Write numbers as words and English names as they sound (`Meridel Ədvayzori`). A script can name its own voice, language, rate and pitch in comment lines at the top (see `voice/cost-to-serve-30.txt`); without them it is read in Azerbaijani by `az-AZ-BabekNeural`.
   Besides Azure voices, a script can use Google Gemini voices (`gemini:Charon`, with a `# style:` line saying how to read it) or ElevenLabs voices (`elevenlabs:George`); these need the `GEMINI_API_KEY` or `ELEVENLABS_API_KEY` repository secret. Gemini voices are saved as WAV.
2. Push it to `main`: the **Make voiceover** workflow runs by itself for the scripts that changed. It can also be run by hand (**Actions → Make voiceover → Run workflow**). It uses the `AZURE_SPEECH_KEY` and `AZURE_SPEECH_REGION` repository secrets and saves MP3s in `audio/<script>/<voice>/`.
3. Render, from the repository root, with Node, Python Playwright, Chrome and ffmpeg installed:

   ```
   npm install
   python3 social/video/build_fonts.py
   python3 social/video/render.py video social/video/xidmet-xerci.html social/out/xidmet-xerci.mp4 social/audio/xidmet-xerci/az-AZ-BabekNeural
   ```

Each scene is slowed down until its paragraph fits, then the voice is mixed in at social-media loudness.

For short videos with a time limit, `--trim` removes the silence around each clip, `--max-pause` shortens long pauses inside a clip, `--tempo` speeds the voice up a little without changing its pitch, and `--lead`, `--gap` and `--hold` shorten the pauses between scenes.

The 30-second cost-to-serve videos (`cost-to-serve-30.html` in English, `xidmet-xerci-30.html` in Azerbaijani) are built from their voice clips, so the words, rows and trucks appear when the voice says them; the Azerbaijani page is timed from the words of its script, so any voice in `audio/xidmet-xerci-30/` can be used, and the voice is sped up just enough to stay under 30 seconds. After the voice changes, build the page again; it prints the render command:

```
python3 social/video/build_cost_to_serve_30.py en
python3 social/video/build_cost_to_serve_30.py az gemini-Charon
python3 social/video/render.py video social/video/xidmet-xerci-30.html social/out/xidmet-xerci-30.mp4 social/audio/xidmet-xerci-30/gemini-Charon --trim --lead 0.2 --gap 0.1 --hold 1.4 --max-pause 0.4 --tempo 1.08
python3 social/video/add_music.py social/out/xidmet-xerci-30 social/music/elegant.mp3 social/out/xidmet-xerci-30-final.mp4 --build 16.4 --under-voice
```

`--under-voice` keeps the voice and puts the music quietly underneath it.

### Any new video: time it to the voice

New videos (from `ftl-ltl-en.html` on) don't need their own builder. In the page, each scene is a `<section class="scene">`, one per paragraph of the voice script, and each thing that appears says when: `data-cue="2|the whole truck"` (when paragraph 2 reaches those words), `data-rel="0.4"` (seconds after its scene starts), or `T.cue('2|words')` in the page's script. Load `timing.js` after `engine.js`. Then:

```
python3 social/video/time_to_voice.py social/video/ftl-ltl-en.html ftl-ltl-en en-US-AndrewMultilingualNeural
python3 social/video/render.py video social/video/ftl-ltl-en.html social/out/ftl-ltl-en.mp4 social/audio/ftl-ltl-en/en-US-AndrewMultilingualNeural --trim --lead 0.2 --gap 0.1 --hold 1.4 --max-pause 0.4
python3 social/video/add_music.py social/out/ftl-ltl-en social/music/elegant.mp3 social/out/ftl-ltl-en-final.mp4 --under-voice
```

`time_to_voice.py` matches the script's sentences and clauses to the pauses in the voice, places each cue word inside its sentence, speeds the voice up only if the video would run past 30 seconds, writes the timing into the page, and prints the render command to use. Run it again after the voice or the script changes.

`video/map.mjs` rebuilds the trade-lane map in `video/map.js` if the cities or routes change (`node social/video/map.mjs`).

## Background music instead of a voice

Render the video once (with a voice folder if you want its slower pace), then put a track under it:

```
python3 social/video/add_music.py social/out/meridel-xidmet-xerci social/music/elegant.mp3 social/out/meridel-xidmet-xerci-music.mp4 --build 16.4
```

`--build` is the moment the track lifts (16.4 s in `elegant.mp3`); it is lined up with the start of the second scene.
