"""Edita o vídeo do produto (o do anúncio de origem, quadrado) para a faixa da descrição GINGPAI.
Uso: python3 editar_video.py <video_origem.mp4> <pasta_de_saida> <slug> "<ini-fim[:corte]>,<ini-fim>,..."
  trechos em segundos, na ordem em que entram. Ex.: "4.3-6.95,7.2-9.0,11.1-12.5,13.6-16.9,0.1-2.1:620:620:50:100"
  :corte opcional = largura:altura:x:y (para tirar texto ou marca que aparece num canto do quadro).
Saída: <slug>-video-pc.mp4 (1600x680, vídeo à direita, área escura à esquerda para a frase),
       <slug>-video-cel.mp4 (720x1080, vídeo embaixo, área escura em cima) e as duas capas .webp (primeiro quadro).
Sem som. Antes de escolher os trechos, monte uma folha com 1 quadro por segundo e OLHE:
  ffmpeg -i origem.mp4 -vf "fps=1,scale=320:-1,tile=8x6" -frames:v 1 folha.jpg
Fora: qualquer trecho com texto, logo ou marca de terceiros, e cores que não são desta página."""
import subprocess, sys, os
from PIL import Image, ImageDraw
src, out, slug, cuts = sys.argv[1], sys.argv[2].rstrip('/') + '/', sys.argv[3], sys.argv[4].split(',')
os.makedirs(out, exist_ok=True); INK = (1, 1, 12); T = out + '_tmp_'
m = Image.new('L', (680, 680), 255); d = ImageDraw.Draw(m)
for x in range(200): d.line([(x, 0), (x, 680)], fill=int(255 * (x / 200) ** 1.5))
m.save(T + 'mpc.png')
m = Image.new('L', (720, 720), 255); d = ImageDraw.Draw(m)
for y in range(150): d.line([(0, y), (720, y)], fill=int(255 * (y / 150) ** 1.5))
m.save(T + 'mcel.png'); Image.new('RGB', (1600, 680), INK).save(T + 'bpc.png'); Image.new('RGB', (720, 1080), INK).save(T + 'bcel.png')
parts = []
for i, c in enumerate(cuts):
    t, *crop = c.split(':', 1); a, b = t.split('-')
    f = f"[0:v]trim={a}:{b},setpts=PTS-STARTPTS"
    if crop: f += f",crop={crop[0]}"
    parts.append(f + f",scale=720:720:flags=lanczos,setsar=1[s{i}]")
fc = ';'.join(parts) + ';' + ''.join(f'[s{i}]' for i in range(len(cuts))) + f"concat=n={len(cuts)}:v=1:a=0,fps=30,format=yuv420p[m]"
run = lambda *a: subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', *a], check=True)
run('-i', src, '-filter_complex', fc, '-map', '[m]', '-an', '-c:v', 'libx264', '-crf', '14', '-preset', 'fast', T + 'master.mp4')
dur = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', T + 'master.mp4'], capture_output=True, text=True).stdout.strip()
enc = ['-an', '-r', '30', '-t', dur, '-c:v', 'libx264', '-preset', 'medium', '-crf', '25', '-movflags', '+faststart']
run('-loop', '1', '-i', T + 'bpc.png', '-i', T + 'master.mp4', '-loop', '1', '-i', T + 'mpc.png', '-filter_complex',
    "[1:v]scale=680:680:flags=lanczos,format=rgba[v];[2:v]format=gray[mk];[v][mk]alphamerge=shortest=1[va];[0:v][va]overlay=920:0:shortest=1,format=yuv420p[o]", '-map', '[o]', *enc, f'{out}{slug}-video-pc.mp4')
run('-loop', '1', '-i', T + 'bcel.png', '-i', T + 'master.mp4', '-loop', '1', '-i', T + 'mcel.png', '-filter_complex',
    "[1:v]format=rgba[v];[2:v]format=gray[mk];[v][mk]alphamerge=shortest=1[va];[0:v][va]overlay=0:360:shortest=1,format=yuv420p[o]", '-map', '[o]', *enc, f'{out}{slug}-video-cel.mp4')
for k in ('pc', 'cel'):
    run('-i', f'{out}{slug}-video-{k}.mp4', '-frames:v', '1', T + k + '.png')
    Image.open(T + k + '.png').convert('RGB').save(f'{out}{slug}-video-{k}-capa.webp', 'WEBP', quality=82, method=6)
    print(k, os.path.getsize(f'{out}{slug}-video-{k}.mp4') // 1024, 'KB', dur, 's')
for f in os.listdir(out):
    if f.startswith('_tmp_'): os.remove(out + f)
