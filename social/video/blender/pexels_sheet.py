"""Contact sheets of Pexels search pages that Firecrawl saved as json (run in a folder with a t/ subfolder; writes P_*.jpg and pex.json: id -> file names)."""
import json,re,glob,subprocess,html,concurrent.futures as cf
from PIL import Image,ImageDraw
from urllib.parse import unquote
V=json.load(open('pex.json')) if glob.glob('pex.json') else {}
for F in sorted(glob.glob('/tmp/claude-tool-results/*/mcp-Firecrawl-blob-*.json')):
    d=json.load(open(F))
    if 'metadata' not in d or 'pexels' not in str(d['metadata'].get('url','')): continue
    h=html.unescape(d.get('rawHtml') or '').replace('\\/','/'); u=unquote(d['metadata']['url']); n=re.sub(r'\W+','-',re.split('videos/',u)[1].replace('?q=','').split('?')[0]).strip('-')
    th={}; 
    for a,b in re.findall(r'https://images\.pexels\.com/videos/(\d+)/([\w./-]+?\.(?:jpe?g|png))',h): th.setdefault(a,b)
    vs={}
    for v in re.findall(r'https://videos\.pexels\.com/video-files/(\d+)/([^"\'\s\\?&]+\.mp4)',h): vs.setdefault(v[0],set()).add(v[1])
    L=list(th)[:40]
    for i in L: V[i]=sorted(set(V.get(i,[]))|vs.get(i,set()))
    def g(i): p=f't/p{i}.jpg'; subprocess.run(['curl','-sL','-m','20','-o',p,f'https://images.pexels.com/videos/{i}/{th[i]}?auto=compress&w=300']); return p
    with cf.ThreadPoolExecutor(16) as ex: ps=list(ex.map(g,L))
    S=Image.new('RGB',(10*170,-(-len(L)//10)*200)); W=ImageDraw.Draw(S)
    for k,(i,p) in enumerate(zip(L,ps)):
        try: im=Image.open(p).convert('RGB'); im.thumbnail((168,185)); S.paste(im,(k%10*170,k//10*200))
        except Exception: pass
        W.text((k%10*170+3,k//10*200+187),i,fill='#0f0')
    S.save(f'P_{n}.jpg',quality=80); print(n,len(L),sum(1 for i in L if V[i]))
json.dump(V,open('pex.json','w')); print(list(V.items())[:4])
