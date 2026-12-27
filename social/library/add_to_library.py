"""Add a finished video to the Meridel video library page.

Usage (from the repo root):
  python3 social/library/add_to_library.py ID DATE "TITLE" AZ.mp4 EN.mp4 "QUEUE HEADING"
  e.g. ... eoq 2026-12-23 "EOQ" social/videos/2026-12-23-eoq-az.mp4 social/videos/2026-12-23-eoq-en.mp4 "EOQ"

Takes the Instagram caption and LinkedIn text from the matching section of
social/videos/QUEUE.md, copies both videos into the library folder
(LIB, default /home/claude/library) and updates videos.json, newest first.
Then publish videos.json and the two new mp4 files to the library artifact
with publish_files (mode patch). A copy of index.html and videos.json is kept
here in social/library/.
"""
import json, os, re, shutil, subprocess, sys

LIB = os.environ.get("LIB", "/home/claude/library")
HERE = os.path.dirname(os.path.abspath(__file__))

def secs(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                          "-of", "csv=p=0", path], capture_output=True, text=True).stdout
    return round(float(out))

def captions(heading):
    text = open("social/videos/QUEUE.md", encoding="utf-8").read()
    for part in re.split(r"^## ", text, flags=re.M)[1:]:
        if heading in part.split("\n", 1)[0]:
            def block(label):
                m = re.search(label + r".*?\n```\n(.*?)\n```", part, re.S)
                return m.group(1) if m else ""
            return block("Instagram caption"), block("English Instagram caption"), block("LinkedIn text")
    sys.exit(f"No section with '{heading}' in social/videos/QUEUE.md")

vid, date, title, az, en, heading = sys.argv[1:7]
ig, igen, li = captions(heading)
if not ig or not igen or not li:
    sys.exit("Caption or LinkedIn text missing in the queue section")
os.makedirs(f"{LIB}/videos", exist_ok=True)
shutil.copy(az, f"{LIB}/videos/{vid}-az.mp4")
shutil.copy(en, f"{LIB}/videos/{vid}-en.mp4")
path = f"{LIB}/videos.json"
data = json.load(open(path, encoding="utf-8")) if os.path.exists(path) else []
data = [v for v in data if v["id"] != vid]
slug = title.replace(" ", "-")
data.append(dict(id=vid, date=date, title=title, azs=secs(az), ens=secs(en), ig=ig, igen=igen, li=li,
                 azFile=f"videos/{vid}-az.mp4", enFile=f"videos/{vid}-en.mp4",
                 azName=f"Meridel-{slug}-AZ.mp4", enName=f"Meridel-{slug}-EN.mp4"))
data.sort(key=lambda v: v["date"], reverse=True)
json.dump(data, open(path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
for f in ("index.html", "videos.json"):
    shutil.copy(f"{LIB}/{f}", f"{HERE}/{f}")
print(f"Added {title}. Publish: videos.json, videos/{vid}-az.mp4, videos/{vid}-en.mp4")
