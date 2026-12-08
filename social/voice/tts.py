"""Turn voice scripts into speech with Azure AI Speech (one MP3 per paragraph).

Run by the "Make voiceover" GitHub workflow, which supplies the key from the
repository secrets. Settings come from environment variables:
  AZURE_SPEECH_KEY, AZURE_SPEECH_REGION   (secrets)
  SCRIPTS  comma-separated names in social/voice/ without .txt
  VOICES   comma-separated Azure voice names, e.g. az-AZ-BabekNeural
  RATE     speaking rate, e.g. 0% or +8%
  PITCH    voice pitch, e.g. 0% or +8%
  LABEL    optional suffix for the output folder, to keep variants apart
A script can also carry its own settings in comment lines at the top, used
when the variable is empty (as it is when the workflow runs on a push):
  # voice: en-US-AndrewMultilingualNeural
  # lang: en-US        (language of the text; default az-AZ)
  # rate: +6%
  # pitch: 0%
Output: social/audio/<script>/<voice>[-<label>]/p01.mp3, p02.mp3, ...
"""
import os
import re
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[2]
NAME = re.compile(r'^[a-z0-9-]+$')
VOICE = re.compile(r'^[a-z]{2,3}-[A-Z]{2}-[A-Za-z]+Neural$')
RATE = re.compile(r'^[+-]?\d{1,2}%$')
LABEL = re.compile(r'^[a-z0-9-]{0,20}$')
LANG = re.compile(r'^[a-z]{2,3}-[A-Z]{2}$')
SETTING = re.compile(r'^#\s*(voice|lang|rate|pitch)\s*:\s*(.+?)\s*$', re.M)
DEFAULTS = {'voice': 'az-AZ-BabekNeural', 'lang': 'az-AZ', 'rate': '+6%', 'pitch': '+6%'}


def paragraphs(text: str) -> list[str]:
    lines = [l for l in text.splitlines() if not l.lstrip().startswith('#')]
    blocks = re.split(r'\n\s*\n', '\n'.join(lines))
    return [' '.join(b.split()) for b in blocks if b.strip()]


def settings(text: str) -> dict:
    """Settings written in the script's own comment lines (# voice: ..., # lang: ...)."""
    return {k: v for k, v in SETTING.findall(text)}


def synth(text: str, voice: str, rate: str, pitch: str, key: str, region: str, lang: str = 'az-AZ') -> bytes:
    body = f'<prosody rate="{rate}" pitch="{pitch}">{escape(text)}</prosody>'
    if voice.split('-')[0] != lang.split('-')[0]:
        # Multilingual voices (e.g. en-US-AndrewMultilingualNeural) are told which language the text is in.
        body = f'<lang xml:lang="{lang}">{body}</lang>'
    ssml = (
        f'<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xml:lang="{lang}">'
        f'<voice name="{voice}">{body}</voice></speak>'
    )
    req = urllib.request.Request(
        f'https://{region}.tts.speech.microsoft.com/cognitiveservices/v1',
        data=ssml.encode('utf-8'),
        headers={
            'Ocp-Apim-Subscription-Key': key,
            'Content-Type': 'application/ssml+xml',
            'X-Microsoft-OutputFormat': 'audio-48khz-192kbitrate-mono-mp3',
            'User-Agent': 'meridel-voiceover',
        },
    )
    for attempt in range(5):
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            if e.code == 429 and attempt < 4:
                time.sleep(3 * (attempt + 1))
                continue
            raise SystemExit(f'Azure returned {e.code} for voice {voice}: {e.read()[:300]!r}')
    raise SystemExit('Azure kept refusing requests')


def main():
    key = os.environ.get('AZURE_SPEECH_KEY', '').strip()
    region = os.environ.get('AZURE_SPEECH_REGION', '').strip().lower()
    if not key or not re.fullmatch(r'[a-z0-9]+', region):
        raise SystemExit('Add AZURE_SPEECH_KEY and AZURE_SPEECH_REGION as repository secrets first.')
    scripts = [s.strip() for s in os.environ.get('SCRIPTS', '').split(',') if s.strip()]
    env_voices = os.environ.get('VOICES', '').strip()
    env_rate = os.environ.get('RATE', '').strip()
    env_pitch = os.environ.get('PITCH', '').strip()
    label = os.environ.get('LABEL', '').strip()
    for s in scripts:
        if not NAME.fullmatch(s):
            raise SystemExit(f'Bad script name: {s}')
    if not LABEL.fullmatch(label):
        raise SystemExit(f'Bad label: {label}')

    chars = 0
    for s in scripts:
        text = (ROOT / 'social/voice' / f'{s}.txt').read_text(encoding='utf-8')
        own = {**DEFAULTS, **settings(text)}
        voices = [v.strip() for v in (env_voices or own['voice']).split(',') if v.strip()]
        rate, pitch, lang = env_rate or own['rate'], env_pitch or own['pitch'], own['lang']
        for v in voices:
            if not VOICE.fullmatch(v):
                raise SystemExit(f'Bad voice name: {v}')
        if not RATE.fullmatch(rate) or not RATE.fullmatch(pitch):
            raise SystemExit(f'Bad rate or pitch: {rate} {pitch}')
        if not LANG.fullmatch(lang):
            raise SystemExit(f'Bad language: {lang}')
        paras = paragraphs(text)
        for v in voices:
            out = ROOT / 'social/audio' / s / (f'{v}-{label}' if label else v)
            out.mkdir(parents=True, exist_ok=True)
            for old in out.glob('p*.mp3'):
                old.unlink()
            for i, p in enumerate(paras, 1):
                (out / f'p{i:02d}.mp3').write_bytes(synth(p, v, rate, pitch, key, region, lang))
                chars += len(p)
            print(f'{s} / {out.name}: {len(paras)} paragraphs ({lang}, rate {rate}, pitch {pitch})', flush=True)
    print(f'about {chars} characters used', flush=True)


if __name__ == '__main__':
    sys.exit(main())
