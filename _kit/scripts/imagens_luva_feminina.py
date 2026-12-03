from PIL import Image, ImageDraw, ImageFont, ImageFilter
import os, math, subprocess
S = '/mnt/user-data/uploads/GINGPAI/Artes/luva-boxe-muay-thai-gingpai/edit/src/'
F = '/mnt/user-data/uploads/GINGPAI/Artes/_fontes/'
O = '/mnt/user-data/outputs/fem/'; G = O + 'galeria/'; L = O + 'landing/final/'
for d in (G, G + 'cores/', L, O + 'loop'): os.makedirs(d, exist_ok=True)
K = 'luva-de-boxe-feminina-gingpai'
AZ = (12, 12, 244); PR = (1, 1, 12); BR = (244, 244, 244); ROSA = (252, 238, 243)
def op(k): return Image.open(S + k + '.png').convert('RGB')
def sharp(im, a=50): return im.filter(ImageFilter.UnsharpMask(radius=1.5, percent=a, threshold=2))
def rs(im, w, h): return sharp(im.resize((w, h), Image.LANCZOS))
def sw(im, p, q=90): im.convert('RGB').save(p, 'WEBP', quality=q, method=6)
def sl(im, p, q=88):
    for qq in (q, 84, 80, 76):
        im.convert('RGB').save(p, 'WEBP', quality=qq, method=6)
        if os.path.getsize(p) <= 150 * 1024: break
FT = ImageFont.truetype(F + 'LeagueGothic.ttf', 230)
def fz(s, w=400):
    f = ImageFont.truetype(F + 'Zalando.ttf', s)
    try: f.set_variation_by_axes([w])
    except Exception: pass
    return f
s7, s8, s9, g5, d07 = op('s7'), op('s8'), op('s9'), op('g5'), op('d07')
rosa = Image.open('/home/claude/fem/ger/cena-rosa-saco.png').convert('RGB')
lil = Image.open('/home/claude/fem/ger/cena-lilas-manopla.png').convert('RGB')

# ---- GALERIA ----
sw(rs(s7, 1024, 1024), G + f'{K}-01-capa-rosa.webp')
C = Image.new('RGB', (2048, 2048), 'white')
C.paste(s7.resize((1000, 1000), Image.LANCZOS), (524, 40))
C.paste(s9.resize((960, 960), Image.LANCZOS), (40, 1060))
C.paste(s8.resize((960, 960), Image.LANCZOS), (1048, 1060))
sw(sharp(C.resize((1024, 1024), Image.LANCZOS), 40), G + f'{K}-02-tres-cores.webp')
sw(rs(rosa.crop((300, 0, 2092, 1792)), 1024, 1024), G + f'{K}-03-treino-saco-rosa.webp')
sw(rs(lil.crop((60, 0, 1852, 1792)), 1024, 1024), G + f'{K}-04-treino-manopla-lilas.webp')
def arte(photo, l1, l2, sub, path, extra=None, bg=BR):
    C = Image.new('RGB', (2048, 2048), bg); dr = ImageDraw.Draw(C)
    dr.text((120, 100), l1, font=FT, fill=PR); dr.text((120, 330), l2, font=FT, fill=AZ)
    y = 610; f = fz(50)
    for t in sub: dr.text((126, y), t, font=f, fill=PR); y += 72
    if photo is not None:
        top = y + 50; h = 2048 - 120 - top; w = int(h * photo.width / photo.height)
        if w > 1808: w = 1808; h = int(w * photo.height / photo.width)
        C.paste(sharp(photo.resize((w, h), Image.LANCZOS), 45), ((2048 - w) // 2, top))
    if extra: extra(C, dr, y)
    sw(C.resize((1024, 1024), Image.LANCZOS), path)
strap = g5.crop((55, 0, 505, 460)); dorso = d07.crop((418, 322, 967, 902))
arte(strap, 'VELCRO', 'QUE ABRAÇA', ['A tira larga dá a volta inteira', 'no punho e firma a luva.'], G + f'{K}-05-velcro-verde.webp', bg=ROSA)
arte(dorso, 'COURO PU', 'POR FORA', ['Com o grafismo branco', 'que marca a GINGPAI.'], G + f'{K}-06-couro-lilas.webp', bg=ROSA)
def tabela(C, dr, y):
    rows = [('6 OZ', '12 a 16 cm', 0), ('8 OZ', '16 a 18 cm', 1), ('10 OZ', '18 a 20 cm', 1), ('12 OZ', '20 a 21 cm', 0), ('14 OZ', '21 a 22 cm', 0), ('16 OZ', '21 a 23 cm', 0)]
    y0 = y + 40; fo = ImageFont.truetype(F + 'LeagueGothic.ttf', 120); fm = fz(52, 500); fh = fz(36, 500)
    dr.text((126, y0), 'PESO', font=fh, fill=(90, 90, 100)); dr.text((470, y0), 'COMPRIMENTO DA MÃO', font=fh, fill=(90, 90, 100)); y0 += 60
    for i, (a, b, on) in enumerate(rows):
        yy = y0 + i * 150
        dr.rectangle([110, yy, 1160, yy + 140], fill=(255, 255, 255) if on else (238, 232, 244))
        if on: dr.rectangle([110, yy, 122, yy + 140], fill=AZ)
        dr.text((140, yy + 6), a, font=fo, fill=AZ); dr.text((470, yy + 42), b, font=fm, fill=PR)
    C.paste(sharp(s7.resize((800, 800), Image.LANCZOS), 40), (1200, y0 + 60))
    dr.text((126, y0 + 6 * 150 + 30), 'Destaque: 8 e 10 oz, os pesos indicados para mãos de 16 a 20 cm.', font=fz(40), fill=PR)
arte(None, 'PESO PELA MÃO', 'NÃO PELO GÊNERO', ['Meça do punho à ponta do dedo médio.', 'Veste um pouco grande: na dúvida, o menor.'], G + f'{K}-07-tabela-tamanhos.webp', tabela, bg=ROSA)
for k, n in (('s7', 'rosa'), ('s9', 'lilas'), ('s8', 'verde')):
    sw(rs(op(k), 1024, 1024), G + f'cores/{K}-cor-{n}.webp')

# ---- DESCRIÇÃO ----
sl(rs(rosa, 1200, 900), L + f'{K}-b1-treino-saco-rosa.webp')
sl(rs(lil, 1200, 900), L + f'{K}-b3-treino-manopla-lilas.webp')
sl(rs(d07.crop((425, 322, 860, 902)), 900, 1200), L + f'{K}-b4-couro-lilas.webp')
sl(rs(s7, 800, 800), L + f'{K}-b5-rosa.webp'); sl(rs(s9, 800, 800), L + f'{K}-b5-lilas.webp')
# loop do velcro verde: aproximação lenta até o selo + pausa
big = g5.crop((0, 0, 560, 470)).resize((2240, 1880), Image.BICUBIC)
start = (110, 0, 455, 460); end = (175, 150, 370, 410)
sl(rs(g5.crop(end), 900, 1200), L + f'{K}-b2-velcro-verde.webp')
N, H = 75, 23
for i in range(N + H):
    t = min(i / (N - 1), 1); e = 0.5 - 0.5 * math.cos(math.pi * t)
    b = [start[j] + (end[j] - start[j]) * e for j in range(4)]
    big.crop(tuple(int(v * 4) for v in b)).resize((600, 800), Image.LANCZOS).save(O + f'loop/f{i:03d}.png')
subprocess.run(['ffmpeg', '-hide_banner', '-loglevel', 'error', '-y', '-framerate', '15', '-i', O + 'loop/f%03d.png',
                '-vf', 'fps=10,scale=450:600:flags=lanczos', '-c:v', 'libwebp_anim', '-q:v', '60', '-compression_level', '6',
                '-loop', '0', '-an', L + f'{K}-b2-velcro-verde-loop.webp'], check=True)
for d in (G, G + 'cores/', L):
    for f in sorted(os.listdir(d)):
        if f.endswith('.webp'): print(d.replace(O, ''), f, os.path.getsize(d + f) // 1024, 'KB')
