"""Cut real stock clips to upright shots with one common look.  python stock.py STORY SRCDIR OUTDIR [only these shots]
STORY has CLIPS = {shot: dict(src='pexels id', url=..., at=start, dur=seconds, x=0..1 crop position, rev=bool, gamma=1., sat=.92)}.
Files are read from SRCDIR/<id>.mp4 and fetched from url when missing. Every source frame is kept (25 per second), so nothing judders."""
import importlib.util, subprocess, sys, concurrent.futures as cf
from pathlib import Path
spec = importlib.util.spec_from_file_location('story', sys.argv[1]); ST = importlib.util.module_from_spec(spec); spec.loader.exec_module(ST); src, out = Path(sys.argv[2]), Path(sys.argv[3]); src.mkdir(exist_ok=True, parents=True); out.mkdir(exist_ok=True, parents=True)


def cut(item):
    name, c = item; f = src / f"{c['src']}.mp4"
    if not f.exists(): subprocess.run(['curl', '-sfL', '-m', '120', '-o', str(f), c['url']], check=True)
    vf = (f"setpts=N/(25*TB),crop='min(iw,ih*9/16)':'min(ih,iw*16/9)':'(iw-ow)*{c.get('x', .5)}':'(ih-oh)/2',scale=1080:1920:flags=lanczos," + ('reverse,' if c.get('rev') else '')
          + f"eq=gamma={c.get('gamma', 1.)}:contrast=1.07:saturation={c.get('sat', .92)},unsharp=5:5:.35,vignette=PI/6")
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-ss', str(c['at']), '-t', str(c['dur']), '-i', str(f), '-an', '-vf', vf, '-r', '25', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '15', '-pix_fmt', 'yuv420p', str(out / f'{name}.mp4')], check=True)


with cf.ThreadPoolExecutor(4) as ex: list(ex.map(cut, [(k, c) for k, c in ST.CLIPS.items() if not sys.argv[4:] or k in sys.argv[4:]]))
print(len(ST.CLIPS), 'clips')
