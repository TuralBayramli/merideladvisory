"""Turns the EXR frames into finished pictures: haze by distance, glow round lamps, film curve, grain.

python grade.py EXRDIR PNGDIR [--size 1080x1920]
"""
import sys, os, glob, argparse, numpy as np, cv2, OpenEXR
ap = argparse.ArgumentParser(); ap.add_argument('src'); ap.add_argument('dst'); ap.add_argument('--size', default='1080x1920'); ap.add_argument('--exp', type=float, default=1.0); ap.add_argument('--look', default='night'); A = ap.parse_args()
W, H = map(int, A.size.split('x')); os.makedirs(A.dst, exist_ok=True)


def read(p):
    ch = {}
    for part in OpenEXR.File(p, separate_channels=True).parts:
        for k, v in part.channels.items(): ch[k] = np.asarray(v.pixels, np.float32)
    g = lambda e: next(v for k, v in ch.items() if k.endswith(e))
    return np.dstack([g('Combined.R'), g('Combined.G'), g('Combined.B')]), next(v for k, v in ch.items() if 'Depth' in k)


def aces(x):
    a = np.array([[.59719, .35458, .04823], [.076, .90834, .01566], [.0284, .13383, .83777]], np.float32); b = np.array([[1.60475, -.53108, -.07367], [-.10208, 1.10813, -.00605], [-.00327, -.07276, 1.07602]], np.float32)
    x = x @ a.T; x = (x * (x + .0245786) - .000090537) / (x * (.983729 * x + .432951) + .238081); return np.clip(x @ b.T, 0, 1)


for p in sorted(glob.glob(os.path.join(A.src, '*.exr'))):
    f = int(os.path.basename(p)[:4]); c, z = read(p); c = np.nan_to_num(np.clip(c, 0, 200)); h, w = z.shape
    z = cv2.morphologyEx(z, cv2.MORPH_CLOSE, np.ones((3, 7), np.uint8))                  # rain drops must not punch holes in the haze
    fog = 1 - np.exp(-np.clip(z, 0, 900) / 260.); fog[z > 5000] = 0; yy = np.linspace(0, 1, h, dtype=np.float32)[:, None, None]
    fogc = np.array([.085, .066, .075], np.float32) * (.55 + .7 * np.exp(-((yy - .60) / .22) ** 2))
    if A.look == 'morning': fogc = np.array([.55, .56, .60], np.float32) * np.ones_like(yy); fog = (1 - np.exp(-np.clip(z, 0, 900) / 1300.)) * (z < 5000)
    if A.look == 'indoor': fogc = np.array([.30, .31, .32], np.float32) * np.ones_like(yy); fog = cv2.GaussianBlur(1 - np.exp(-np.clip(z, 0, 40) / 420.), (0, 0), h * .008)     # soft: dark gaps between racks must not get hard grey patches
    c = c * (1 - fog[..., None] * .8) + fogc * fog[..., None]
    hot = np.minimum(np.maximum(c - ({'morning': 1.6, 'indoor': 1.3}.get(A.look, .9)), 0), 14); bl = np.zeros_like(c)
    for s, k in ((.003, .22), (.012, .12), (.04, .075), (.11, .045)): bl += cv2.GaussianBlur(hot, (0, 0), s * h) * k * (1 if s < .01 else 1.25)
    c = c + bl * np.array([1.06, .97, .9], np.float32)
    x = aces(np.clip(c, 0, None) * ({'morning': 1.45, 'indoor': 1.35}.get(A.look, 1.75)) * A.exp); x = np.where(x <= .0031308, x * 12.92, 1.055 * np.power(np.maximum(x, 1e-8), 1 / 2.4) - .055)
    x = x.astype(np.float32); x = np.clip(cv2.resize(x, (W, H), interpolation=cv2.INTER_CUBIC), 0, 1) if (w, h) != (W, H) else x
    if A.look != 'night': x = x + .20 * (x * x * (3 - 2 * x) - x); g = x.mean(2, keepdims=True); x = np.clip(g + (x - g) * 1.06, 0, 1)
    x += (cv2.GaussianBlur(x, (0, 0), 1.2) - x) * -.45                                   # sharpen
    X, Y = np.meshgrid(np.linspace(-1, 1, W), np.linspace(-1, 1, H)); x *= (1 - .20 * np.clip(X * X * .6 + Y * Y * .7, 0, 1.3))[..., None]
    x += np.random.default_rng(f).normal(0, .010, (H, W, 1)).astype(np.float32)
    cv2.imwrite(os.path.join(A.dst, f'{f:04d}.png'), (np.clip(x[..., ::-1], 0, 1) * 255 + .5).astype(np.uint8), [cv2.IMWRITE_PNG_COMPRESSION, 1])
