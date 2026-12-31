"""Render one part of render.json on one machine: python part.py PART PARTS OUTDIR. Frames land in OUTDIR/<shot>/0000.png.
Without "shots" the whole scene is one shot named after "name"."""
import json, os, subprocess, sys
part, parts, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]; d = json.load(open('render.json')); shots = d.get('shots') or {'': d['frames']}
for s, n in shots.items():                      # every machine takes a slice of every shot, so all finish together
    a, b = n * part // parts, n * (part + 1) // parts; look = d.get('looks', {}).get(s, d['look']); exr = f'/tmp/exr/{s or "all"}'
    if a == b: continue
    subprocess.run([sys.executable, d['scene'], exr, str(a), str(b), '--size', d['size'], '--samples', str(d['samples']), '--look', look] + (['--shot', s] if s else []), check=True)
    subprocess.run([sys.executable, 'grade.py', exr, f'{out}/{s or d["name"]}', '--look', look], check=True); subprocess.run(['rm', '-rf', exr])
