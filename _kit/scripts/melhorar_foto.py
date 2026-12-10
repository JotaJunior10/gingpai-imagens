"""Melhora a qualidade de uma foto real do produto SEM mudar o produto, e prova que não mudou.

Uso: python melhorar_foto.py <entrada> <saida.webp|.png> [--lado 2048] [--nitidez 40] [--sem-ia]

Passos:
  1. Se a foto é menor que o tamanho final (--lado, lado maior), amplia com Real-ESRGAN
     (realesrgan-x4plus, local, na GPU). Ele reconstrói nitidez e textura, não redesenha.
     Nunca use gerador de imagem (Gemini) para "melhorar" foto do produto.
  2. Reduz para o tamanho final (Lanczos) e aplica nitidez leve (UnsharpMask).
  3. Conferência de fidelidade: reduz a melhorada de volta ao tamanho original e compara
     com o original. Estrutura (SSIM) e cor (Delta E 2000, média e p95). Fora do limite = REPROVADA.
  4. Gera <saida>-conferencia.jpg: original × melhorada, inteira e no trecho com mais detalhe
     (em geral logo, letreiro ou costura), ampliado. Olhe antes de usar.

Saída: código 0 = aprovada, 2 = reprovada (o arquivo é gravado, mas não use).
Executável: variável REALESRGAN_EXE ou <pasta GINGPAI>/ferramentas/realesrgan/realesrgan-ncnn-vulkan.exe
Atenção: a ampliação com IA pode alisar textura (couro, tecido, faixa metálica). Se o trecho
ampliado da folha mostrar a textura sumindo, refaça com --sem-ia.
"""
import argparse
import os
import subprocess
import sys
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from skimage.color import deltaE_ciede2000, rgb2lab
from skimage.metrics import structural_similarity

# padrão: <pasta GINGPAI>/ferramentas/realesrgan, ao lado do clone gingpai-imagens
EXE = Path(os.environ.get("REALESRGAN_EXE", Path(__file__).resolve().parents[3]
                          / "ferramentas" / "realesrgan" / "realesrgan-ncnn-vulkan.exe"))
LIMITES = {"ssim": 0.92, "de_media": 2.5, "de_p95": 6.0}


def ampliar_ia(img: Image.Image) -> Image.Image:
    if not EXE.is_file():
        raise SystemExit(f"Real-ESRGAN não encontrado em {EXE} (ou rode com --sem-ia)")
    with tempfile.TemporaryDirectory() as t:
        ent, sai = Path(t) / "in.png", Path(t) / "out.png"
        img.save(ent)
        r = subprocess.run([str(EXE), "-i", str(ent), "-o", str(sai), "-n", "realesrgan-x4plus"],
                           cwd=EXE.parent, capture_output=True, text=True)
        if r.returncode != 0 or not sai.is_file():
            raise SystemExit("Real-ESRGAN falhou: " + (r.stderr or r.stdout)[-400:])
        return Image.open(sai).convert("RGB")


def melhorar(img: Image.Image, lado: int, nitidez: int, usar_ia: bool) -> tuple[Image.Image, bool]:
    w, h = img.size
    escala = lado / max(w, h)
    usou_ia = False
    if escala > 1 and usar_ia:
        img = ampliar_ia(img)
        usou_ia = True
    alvo = (round(w * escala), round(h * escala))
    if img.size != alvo:
        img = img.resize(alvo, Image.LANCZOS)
    if nitidez:
        img = img.filter(ImageFilter.UnsharpMask(radius=1.2, percent=nitidez, threshold=2))
    return img, usou_ia


def conferir(orig: Image.Image, nova: Image.Image) -> dict:
    volta = nova.resize(orig.size, Image.LANCZOS)
    a = np.asarray(orig, dtype=np.float64) / 255
    b = np.asarray(volta, dtype=np.float64) / 255
    ssim = structural_similarity(a, b, channel_axis=2, data_range=1.0)
    de = deltaE_ciede2000(rgb2lab(a), rgb2lab(b))
    m = {"ssim": float(ssim), "de_media": float(de.mean()), "de_p95": float(np.percentile(de, 95))}
    m["aprovada"] = (m["ssim"] >= LIMITES["ssim"] and m["de_media"] <= LIMITES["de_media"]
                     and m["de_p95"] <= LIMITES["de_p95"])
    return m


def trecho_detalhe(img: Image.Image, frac: float = 0.25) -> tuple[int, int, int, int]:
    """Janela com mais bordas (logo, letreiro, costura)."""
    g = np.asarray(img.convert("L").resize((256, round(256 * img.height / img.width))), dtype=np.float64)
    ed = np.abs(np.diff(g, axis=0))[:, :-1] + np.abs(np.diff(g, axis=1))[:-1, :]
    jw, jh = max(8, int(ed.shape[1] * frac)), max(8, int(ed.shape[0] * frac))
    integ = ed.cumsum(0).cumsum(1)
    melhor, pos = -1.0, (0, 0)
    for y in range(0, ed.shape[0] - jh, 4):
        for x in range(0, ed.shape[1] - jw, 4):
            s = integ[y + jh - 1, x + jw - 1] - (integ[y - 1, x + jw - 1] if y else 0) \
                - (integ[y + jh - 1, x - 1] if x else 0) + (integ[y - 1, x - 1] if x and y else 0)
            if s > melhor:
                melhor, pos = s, (x, y)
    k = img.width / ed.shape[1]
    x0, y0 = int(pos[0] * k), int(pos[1] * k)
    return x0, y0, int(x0 + jw * k), int(y0 + jh * k)


def folha(orig: Image.Image, nova: Image.Image, m: dict, destino: Path) -> None:
    L = 600
    def caber(im):
        im = im.copy(); im.thumbnail((L, L), Image.LANCZOS); return im
    caixa = trecho_detalhe(orig)
    k = nova.width / orig.width
    c_or = orig.crop(caixa).resize((L, round(L * (caixa[3] - caixa[1]) / (caixa[2] - caixa[0]))), Image.NEAREST)
    c_nv = nova.crop(tuple(int(v * k) for v in caixa)).resize(c_or.size, Image.LANCZOS)
    linhas = [(caber(orig), caber(nova)), (c_or, c_nv)]
    H = sum(max(a.height, b.height) for a, b in linhas) + 70
    F = Image.new("RGB", (2 * L + 30, H), (245, 245, 245)); d = ImageDraw.Draw(F)
    status = "APROVADA" if m["aprovada"] else "REPROVADA"
    d.text((10, 8), f"{status}  SSIM {m['ssim']:.3f}  dE media {m['de_media']:.2f}  dE p95 {m['de_p95']:.2f}",
           fill=(0, 120, 0) if m["aprovada"] else (190, 0, 0))
    d.text((10, 28), "esquerda: original   |   direita: melhorada   |   embaixo: trecho com mais detalhe",
           fill=(60, 60, 60))
    y = 60
    for a, b in linhas:
        F.paste(a, (10, y)); F.paste(b, (L + 20, y)); y += max(a.height, b.height) + 5
    F.save(destino, quality=88)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("entrada"); ap.add_argument("saida")
    ap.add_argument("--lado", type=int, default=2048, help="lado maior final (padrão 2048)")
    ap.add_argument("--nitidez", type=int, default=40, help="0 a 80 (padrão 40)")
    ap.add_argument("--sem-ia", action="store_true", help="não usa Real-ESRGAN")
    a = ap.parse_args(argv)
    orig = Image.open(a.entrada).convert("RGB")
    nova, usou_ia = melhorar(orig, a.lado, a.nitidez, not a.sem_ia)
    saida = Path(a.saida)
    if saida.suffix.lower() == ".webp":
        nova.save(saida, "WEBP", quality=90, method=6)
    else:
        nova.save(saida)
    m = conferir(orig, nova)
    folha(orig, nova, m, saida.with_name(saida.stem + "-conferencia.jpg"))
    print(f"{'APROVADA' if m['aprovada'] else 'REPROVADA'} · {orig.size} -> {nova.size} · "
          f"{'Real-ESRGAN' if usou_ia else 'sem IA'} · SSIM {m['ssim']:.3f} · "
          f"ΔE média {m['de_media']:.2f} · ΔE p95 {m['de_p95']:.2f}")
    return 0 if m["aprovada"] else 2


if __name__ == "__main__":
    sys.exit(main())
