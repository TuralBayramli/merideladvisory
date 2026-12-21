"""Put background music under a rendered video.

  python3 social/video/add_music.py WORKDIR TRACK OUTFILE [--build SECONDS]

WORKDIR is the folder render.py leaves next to a video (picture.mp4 and
timing.json). With --build, the music starts at the point where that moment of
the track (its first build-up, in seconds) lands on the start of the second
scene. The music fades in and out and is set to social-media loudness.

With --under-voice, the voice that render.py mixed (voice.m4a in WORKDIR) is
kept and the music goes quietly underneath it.
"""
import argparse
import json
import subprocess
from pathlib import Path

FADE_IN = 0.8
FADE_OUT = 3.0
LOUDNESS = 'I=-16:TP=-1.5:LRA=11'
BED = 'I=-36:TP=-9:LRA=11'   # music under a voice, about 20 LU below it, so the talking leads
# Under a voice, take the low rumble out and dip the speech range so the music never competes with the words.
BED_EQ = 'highpass=f=140,equalizer=f=1800:t=q:w=0.8:g=-5,equalizer=f=3500:t=q:w=1:g=-3'


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('workdir')
    ap.add_argument('track')
    ap.add_argument('outfile')
    ap.add_argument('--build', type=float, default=None, help='seconds into the track where it builds up')
    ap.add_argument('--under-voice', action='store_true', help='keep the voice in WORKDIR/voice.m4a and put the music under it')
    a = ap.parse_args()

    work = Path(a.workdir)
    timing = json.loads((work / 'timing.json').read_text())
    total = timing['total']
    starts = timing['scene_starts']
    offset = max(0.0, a.build - starts[1]) if a.build is not None and len(starts) > 1 else 0.0
    chain = (f'atrim=start={offset:.3f}:duration={total:.3f},asetpts=PTS-STARTPTS,'
             f'afade=t=in:d={FADE_IN},afade=t=out:st={total - FADE_OUT:.3f}:d={FADE_OUT}')
    if a.under_voice:
        chain += ',' + BED_EQ

    # Measure first, then set the loudness with one even gain change.
    level = BED if a.under_voice else LOUDNESS
    log = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', a.track, '-af',
                          f'{chain},loudnorm={level}:print_format=json', '-f', 'null', '-'],
                         capture_output=True, text=True, check=True).stderr
    m = json.loads(log[log.rindex('{'):log.rindex('}') + 1])
    norm = (f'loudnorm={level}:measured_I={m["input_i"]}:measured_TP={m["input_tp"]}:measured_LRA={m["input_lra"]}'
            f':measured_thresh={m["input_thresh"]}:offset={m["target_offset"]}:linear=true')

    out = Path(a.outfile)
    tmp = out.with_name(out.stem + '.part.mp4')
    if a.under_voice:
        voice = work / 'voice.m4a'
        if not voice.exists():
            raise SystemExit(f'{voice} is missing: render the video with a voice first')
        inputs = ['-i', str(work / 'picture.mp4'), '-i', a.track, '-i', str(voice)]
        graph = (f'[1:a]{chain},{norm},aresample=48000[m];[2:a]aresample=48000[v];'
                 '[v][m]amix=inputs=2:normalize=0:duration=first,alimiter=limit=0.84:level=false[a]')
    else:
        inputs = ['-i', str(work / 'picture.mp4'), '-i', a.track]
        graph = f'[1:a]{chain},{norm},aresample=48000[a]'
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', *inputs,
                    '-filter_complex', graph,
                    '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k',
                    '-shortest', '-movflags', '+faststart', str(tmp)], check=True)
    tmp.rename(out)
    print(f'wrote {out} ({total:.1f}s, music from {offset:.1f}s of the track)')


if __name__ == '__main__':
    main()
