"""Gera cenas de uso com o Gemini a partir da foto real do produto (referência).
Uso: python3 gen.py <nome> <ref.png> <aspect> "<prompt>"  — a chave vem do .env, nunca é impressa."""
import base64, json, os, sys, urllib.request

env = {}
for line in open('/mnt/user-data/uploads/c59a252e-.env'):
    if '=' in line:
        k, v = line.strip().split('=', 1); env[k] = v
KEY = env['GEMINI_API_KEY']
name, ref, aspect, prompt = sys.argv[1:5]
MODEL = 'gemini-3-pro-image'
body = {
    'contents': [{'parts': [
        {'inline_data': {'mime_type': 'image/png', 'data': base64.b64encode(open(ref, 'rb').read()).decode()}},
        {'text': prompt},
    ]}],
    'generationConfig': {'responseModalities': ['IMAGE'], 'imageConfig': {'aspectRatio': aspect, 'imageSize': '2K'}},
}
req = urllib.request.Request(
    f'https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent',
    data=json.dumps(body).encode(), headers={'Content-Type': 'application/json', 'x-goog-api-key': KEY})
try:
    r = json.load(urllib.request.urlopen(req, timeout=240))
except urllib.error.HTTPError as e:
    print('ERRO HTTP', e.code, e.read()[:400].decode(errors='ignore')); sys.exit(1)
os.makedirs('/home/claude/fem/ger', exist_ok=True)
n = 0
for c in r.get('candidates', []):
    for p in c.get('content', {}).get('parts', []):
        d = p.get('inlineData') or p.get('inline_data')
        if d:
            n += 1
            out = f'/home/claude/fem/ger/{name}.png' if n == 1 else f'/home/claude/fem/ger/{name}-{n}.png'
            open(out, 'wb').write(base64.b64decode(d['data'])); print('ok', out)
if not n:
    print('sem imagem', json.dumps(r)[:500])
open(f'/home/claude/fem/ger/{name}.prompt.txt', 'w').write(f'modelo: {MODEL}\nreferência: {os.path.basename(ref)}\nproporção: {aspect}\n\n{prompt}\n')
