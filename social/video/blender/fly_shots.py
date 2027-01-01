"""Two drawn shots for the book-about-flies story, over a blurred real clip: two shops pushing each other's price up (climb) and the price falling (drop).
python fly_shots.py climb|drop LANG CLIP.mp4 OUT.mp4
The steps are worked out from the two published rules (0.9983 and 1.270589) back from the peak of $23,698,655.93. They match the prices Michael Eisen wrote down on the way ($1.73m, 2.79m and 3.54m)."""
import json, subprocess, sys
from pathlib import Path
import cv2, numpy as np
from playwright.sync_api import sync_playwright
VID = Path(__file__).resolve().parents[1]; W, H, FPS = 1080, 1920, 30; kind, lang, clip, out = sys.argv[1:5]; SECS = dict(climb=5.6, drop=4.6)[kind]
R = .9983 * 1.270589; B = [23698655.93 / R ** (10 - k) for k in range(11)]; A = [b / 1.270589 for b in B]
L = dict(en=dict(s1='Shop 1', s2='Shop 2', r1='a little cheaper', r2='+27%', n='Calculated from the two rules'), az=dict(s1='Mağaza 1', s2='Mağaza 2', r1='bir az ucuz', r2='+27%', n='İki qaydaya görə hesablanıb'))[lang]
JS = '''const B=%s,A=%s,L=%s,az=%s;
const f=v=>{let s=v.toFixed(2).split('.');return az?s[0].replace(/\\B(?=(\\d{3})+$)/g,'\\u00a0')+','+s[1]+'\\u00a0$':'$'+s[0].replace(/\\B(?=(\\d{3})+$)/g,',')+'.'+s[1]};
function climb(t){const u=Math.max(0,Math.min(20,(t-.2)/.115)),n=Math.floor(u),b=Math.min(10,Math.floor(n/2)),a=Math.min(10,Math.floor((n+1)/2));const last=n%%2==0?1:0,fl=Math.max(0,1-(u-n)*1.4);
 pa.textContent=f(A[a]);pb.textContent=f(B[b]);ca.style.background=(!last&&n)?`rgb(255,${255-50*fl},${255-190*fl})`:'#fff';cb.style.background=(last&&n)?`rgb(255,${255-50*fl},${255-190*fl})`:'#fff';
 const X=k=>70+k*78,Y=v=>470-v/B[10]*430;let p='';const m=u/2;for(let k=0;k<=m;k+=.1)p+=(p?'L':'M')+X(k)+' '+Y(B[0]*Math.pow(%r,k));ln.setAttribute('d',p);const v=B[0]*Math.pow(%r,m);dt.setAttribute('cx',X(m));dt.setAttribute('cy',Y(v))}
function drop(t){const k=Math.max(0,Math.min(1,(t-%s)/.75)),e=k*k*(3-2*k);const v=Math.exp(Math.log(B[10])*(1-e)+Math.log(106.23)*e);pb.textContent=f(k<1?v:106.23);pb.style.color=k<1?'#14213a':'#0a7d3c';cb.style.transform=`translateY(${e*150-75}px) rotate(${k>0&&k<1?Math.sin(t*60)*.8:0}deg)`}''' % (json.dumps(B), json.dumps(A), json.dumps(L), 'true' if lang == 'az' else 'false', R, R, sys.argv[5] if len(sys.argv) > 5 else '.8')
card = lambda i, n, r, p, top: f'<div id="c{i}" style="position:absolute;left:80px;width:920px;top:{top}px;height:215px;border-radius:34px;background:#fff;box-shadow:0 20px 60px rgba(0,0,0,.5);color:#14213a"><div style="position:absolute;left:44px;top:22px;font:600 46px Barlow">{n}</div><div style="position:absolute;right:44px;top:22px;font:600 46px Barlow;color:#b5471f">{r}</div><div id="p{i}" style="position:absolute;left:0;width:920px;top:82px;text-align:center;font:400 96px/1.2 Anton;font-variant-numeric:tabular-nums"></div></div>'
if kind == 'climb': body = f'<svg style="position:absolute;left:80px;top:285px" width="920" height="500"><path d="M40 10V480H900" fill="none" stroke="#fff" stroke-opacity=".55" stroke-width="5"/><path id="ln" fill="none" stroke="#ffc414" stroke-width="14" stroke-linecap="round" stroke-linejoin="round"/><circle id="dt" r="20" fill="#fff"/></svg>' + card('a', L['s1'], L['r1'], '', 810) + card('b', L['s2'], L['r2'], '', 1050) + f'<div style="position:absolute;left:0;width:1080px;top:1278px;text-align:center;font:500 32px Barlow;color:#dfe6f2">{L["n"]}</div>'
else: body = '<div id="cb" style="position:absolute;left:70px;width:940px;top:690px;height:290px;border-radius:40px;background:#fff;box-shadow:0 20px 60px rgba(0,0,0,.5)"><div id="pb" style="text-align:center;font:400 138px/290px Anton;color:#14213a;font-variant-numeric:tabular-nums"></div></div>'
html = f'<html><head><style>{(VID/"story/story.css").read_text()} html,body{{margin:0;background:transparent!important}}</style></head><body>{body}<script>for(const i of ["pa","pb","ca","cb","ln","dt"])window[i]=document.getElementById(i);{JS}</script></body></html>'
c = cv2.VideoCapture(clip); yes, im = c.read(); n = int(c.get(7)); e = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-c:v', 'libx264', '-crf', '15', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(viewport=dict(width=W, height=H)); f = VID / f'story/_fly_{kind}_{lang}.html'; f.write_text(html, encoding='utf-8'); pg.goto(f.as_uri()); pg.evaluate(f'{kind}(0)'); pg.evaluate('document.fonts.ready'); pg.wait_for_timeout(200)
    for i in range(int(SECS * FPS)):
        if i and i < n: ok, g = c.read(); im = g if ok else im
        h, w = im.shape[:2]; cw = int(h * 9 / 16); q = cv2.resize(im[:, (w - cw) // 2:(w + cw) // 2], (W // 4, H // 4), interpolation=cv2.INTER_AREA); q = cv2.resize(cv2.GaussianBlur(q, (0, 0), 5), (W, H)).astype(np.float32) * np.float32([.62, .45, .38])
        pg.evaluate(f'{kind}({i / FPS})'); o = cv2.imdecode(np.frombuffer(pg.screenshot(omit_background=True), np.uint8), cv2.IMREAD_UNCHANGED).astype(np.float32); al = o[..., 3:] / 255
        e.stdin.write(np.clip(q * (1 - al) + o[..., :3] * al, 0, 255).astype(np.uint8).tobytes())
    f.unlink(); b.close()
e.stdin.close(); assert e.wait() == 0
