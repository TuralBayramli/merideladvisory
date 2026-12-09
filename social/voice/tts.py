"""Turn voice scripts into speech, one file per paragraph: Azure AI Speech by
default, or Google Gemini (voice "gemini:Charon") or ElevenLabs
(voice "elevenlabs:George") when their keys are set.

Run by the "Make voiceover" GitHub workflow, which supplies the key from the
repository secrets. Settings come from environment variables:
  AZURE_SPEECH_KEY, AZURE_SPEECH_REGION   (secrets)
  GEMINI_API_KEY, ELEVENLABS_API_KEY      (secrets, only for those voices)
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
  # style: Say calmly and confidently, like a business presenter   (Gemini only)
Output: social/audio/<script>/<voice>[-<label>]/p01.mp3, p02.mp3, ... (WAV for
Gemini voices; the folder for "gemini:Charon" is "gemini-Charon").
"""
import base64
import io
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
import wave
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[2]
NAME = re.compile(r'^[a-z0-9-]+$')
VOICE = re.compile(r'^([a-z]{2,3}-[A-Z]{2}-[A-Za-z]+Neural|(gemini|elevenlabs):[A-Za-z0-9_-]{2,40})$')
RATE = re.compile(r'^[+-]?\d{1,2}%$')
LABEL = re.compile(r'^[a-z0-9-]{0,20}$')
LANG = re.compile(r'^[a-z]{2,3}-[A-Z]{2}$')
SETTING = re.compile(r'^#\s*(voice|lang|rate|pitch|style)\s*:\s*(.+?)\s*$', re.M)
DEFAULTS = {'voice': 'az-AZ-BabekNeural', 'lang': 'az-AZ', 'rate': '+6%', 'pitch': '+6%', 'style': ''}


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


def post(url: str, body: dict, headers: dict, who: str, tries: int = 8):
    """POST JSON and return the raw answer, waiting and trying again when the service is busy."""
    req = urllib.request.Request(url, data=json.dumps(body).encode('utf-8'),
                                 headers={'Content-Type': 'application/json', 'User-Agent': 'meridel-voiceover', **headers})
    for attempt in range(tries):
        try:
            with urllib.request.urlopen(req, timeout=180) as r:
                return r.read()
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 502, 503) and attempt < tries - 1:
                time.sleep(15 * (attempt + 1))
                continue
            raise RuntimeError(f'{who} returned {e.code}: {e.read()[:400]!r}')
    raise RuntimeError(f'{who} kept refusing requests')


GEMINI_MODELS = ['gemini-3.1-flash-tts-preview', 'gemini-2.5-pro-preview-tts', 'gemini-2.5-flash-preview-tts']
used_model = {}


def gemini(text: str, voice: str, style: str, lang: str, key: str) -> bytes:
    """Speech from a Gemini TTS model, as WAV. The style line tells the model how to say it.
    The first model in GEMINI_MODELS (or GEMINI_TTS_MODEL) that this key can use is taken."""
    prompt = f'{style}:\n{text}' if style else text
    wanted = os.environ.get('GEMINI_TTS_MODEL', '').strip()
    models = [used_model['gemini']] if 'gemini' in used_model else ([wanted] if wanted else GEMINI_MODELS)
    data, errors = None, []
    for model in models:
        speech = {'voiceConfig': {'prebuiltVoiceConfig': {'voiceName': voice}}, 'languageCode': lang}
        url = f'https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent'
        while data is None:
            body = {'contents': [{'parts': [{'text': prompt}]}],
                    'generationConfig': {'responseModalities': ['AUDIO'], 'speechConfig': speech}}
            try:
                data = json.loads(post(url, body, {'x-goog-api-key': key}, f'Gemini ({model}, {voice})'))
                used_model['gemini'] = model
            except RuntimeError as e:
                if ' 400:' in str(e) and 'languageCode' in speech:
                    speech.pop('languageCode')  # some models choose the language from the text themselves
                    continue
                if ' 404:' in str(e) or ' 403:' in str(e):
                    errors.append(str(e))       # this key cannot use that model: try the next one
                    break
                raise
        if data is not None:
            break
    if data is None:
        raise RuntimeError(' / '.join(errors) or 'no Gemini model answered')
    part = data['candidates'][0]['content']['parts'][0]['inlineData']
    m = re.search(r'rate=(\d+)', part.get('mimeType', ''))
    buf = io.BytesIO()
    with wave.open(buf, 'wb') as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(int(m.group(1)) if m else 24000)
        w.writeframes(base64.b64decode(part['data']))
    return buf.getvalue()


def reusable(folder: str, lang: str, style: str, own_script: str) -> dict:
    """Gemini clips already in social/audio from this voice, with the same language and style, by
    paragraph text: a line said in an earlier video (such as the closing name) is copied, not asked
    for again, which saves the free key's small daily limit. Texts come from texts.json beside the
    clips or, for clips made before texts.json existed, from their script (not the one being made,
    whose text may just have changed)."""
    found = {}
    for about in sorted((ROOT / 'social/audio').glob(f'*/{folder}/about.txt')):
        lines = about.read_text(encoding='utf-8').splitlines()
        if len(lines) < 2 or not lines[0].endswith(f'({lang})') or not lines[1].endswith(f'style: {style or "none"}'):
            continue
        saved = about.parent / 'texts.json'
        script = ROOT / 'social/voice' / f'{about.parent.parent.name}.txt'
        if saved.exists():
            texts = json.loads(saved.read_text(encoding='utf-8'))
        elif script.exists() and script.stem != own_script:
            texts = paragraphs(script.read_text(encoding='utf-8'))
        else:
            continue
        for i, text in enumerate(texts, 1):
            clip = about.parent / f'p{i:02d}.wav'
            if clip.exists():
                found.setdefault(text, clip)
    return found


_eleven_ids = {}


def elevenlabs(text: str, voice: str, rate: str, lang: str, key: str) -> bytes:
    """Speech from ElevenLabs, as MP3. The voice is a name from the account's voices, or a voice ID."""
    if voice not in _eleven_ids:
        if re.fullmatch(r'[A-Za-z0-9]{20}', voice):
            _eleven_ids[voice] = voice
        else:
            req = urllib.request.Request('https://api.elevenlabs.io/v1/voices', headers={'xi-api-key': key, 'User-Agent': 'meridel-voiceover'})
            with urllib.request.urlopen(req, timeout=60) as r:
                voices = json.load(r)['voices']
            found = [v['voice_id'] for v in voices if re.split(r'\s+-\s+|\s', v['name'].strip())[0].lower() == voice.lower()]
            if not found:
                raise RuntimeError(f'no ElevenLabs voice called {voice} in this account')
            _eleven_ids[voice] = found[0]
    model = os.environ.get('ELEVENLABS_MODEL', '').strip() or 'eleven_v4'
    speed = max(0.7, min(1.2, 1 + int(rate.rstrip('%')) / 100))
    url = f'https://api.elevenlabs.io/v1/text-to-speech/{_eleven_ids[voice]}?output_format=mp3_44100_128'
    body = {'text': text, 'model_id': model, 'language_code': lang.split('-')[0], 'voice_settings': {'speed': speed}}
    try:
        return post(url, body, {'xi-api-key': key, 'Accept': 'audio/mpeg'}, f'ElevenLabs ({model}, {voice})')
    except RuntimeError as e:
        if ' 400:' not in str(e):
            raise
        body.pop('voice_settings')               # a model that does not take a speed setting
        return post(url, body, {'xi-api-key': key, 'Accept': 'audio/mpeg'}, f'ElevenLabs ({model}, {voice})')


def main():
    key = os.environ.get('AZURE_SPEECH_KEY', '').strip()
    region = os.environ.get('AZURE_SPEECH_REGION', '').strip().lower()
    keys = {'gemini': os.environ.get('GEMINI_API_KEY', '').strip(),
            'elevenlabs': os.environ.get('ELEVENLABS_API_KEY', '').strip()}
    failed = []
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
        rate, pitch, lang, style = env_rate or own['rate'], env_pitch or own['pitch'], own['lang'], own['style']
        for v in voices:
            if not VOICE.fullmatch(v):
                raise SystemExit(f'Bad voice name: {v}')
        if not RATE.fullmatch(rate) or not RATE.fullmatch(pitch):
            raise SystemExit(f'Bad rate or pitch: {rate} {pitch}')
        if not LANG.fullmatch(lang):
            raise SystemExit(f'Bad language: {lang}')
        paras = paragraphs(text)
        for v in voices:
            engine, _, name = v.partition(':') if ':' in v else ('azure', '', v)
            if engine == 'azure' and (not key or not re.fullmatch(r'[a-z0-9]+', region)):
                failed.append(f'{v}: add the AZURE_SPEECH_KEY and AZURE_SPEECH_REGION secrets')
                continue
            if engine != 'azure' and not keys[engine]:
                failed.append(f'{v}: add the {engine.upper()}_API_KEY secret')
                continue
            folder = v.replace(':', '-')
            out = ROOT / 'social/audio' / s / (f'{folder}-{label}' if label else folder)
            cache = reusable(folder, lang, style, s) if engine == 'gemini' else {}
            reused = 0
            try:
                made = []
                for i, p in enumerate(paras, 1):
                    if p in cache:
                        made.append((f'p{i:02d}.wav', cache[p].read_bytes()))
                        reused += 1
                        continue
                    if engine == 'gemini':
                        made.append((f'p{i:02d}.wav', gemini(p, name, style, lang, keys['gemini'])))
                    elif engine == 'elevenlabs':
                        made.append((f'p{i:02d}.mp3', elevenlabs(p, name, rate, lang, keys['elevenlabs'])))
                    else:
                        made.append((f'p{i:02d}.mp3', synth(p, v, rate, pitch, key, region, lang)))
                    chars += len(p)
            except (RuntimeError, KeyError, IndexError) as e:
                failed.append(f'{v}: {e}')
                continue
            out.mkdir(parents=True, exist_ok=True)
            for old in [*out.glob('p*.mp3'), *out.glob('p*.wav')]:
                old.unlink()
            for fname, audio in made:
                (out / fname).write_bytes(audio)
            how = {'gemini': f'Gemini model {used_model.get("gemini", "?")}, style: {style or "none"}',
                   'elevenlabs': f'ElevenLabs model {os.environ.get("ELEVENLABS_MODEL", "").strip() or "eleven_v4"}, rate {rate}',
                   'azure': f'Azure, rate {rate}, pitch {pitch}'}[engine]
            (out / 'about.txt').write_text(f'{v} ({lang})\n{how}\n', encoding='utf-8')
            (out / 'texts.json').write_text(json.dumps(paras, ensure_ascii=False, indent=1) + '\n', encoding='utf-8')
            print(f'{s} / {out.name}: {len(paras)} paragraphs ({lang}, rate {rate}, pitch {pitch})'
                  + (f', {reused} copied from earlier clips' if reused else ''), flush=True)
    print(f'about {chars} characters used', flush=True)
    for f in failed:
        print(f'NOT MADE  {f}', flush=True)
    if failed and not chars:
        raise SystemExit('No speech was made.')


if __name__ == '__main__':
    sys.exit(main())
