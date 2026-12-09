"""Conferência visual da descrição GINGPAI antes de qualquer entrega.
Uso: python3 conferir_pagina.py <pasta_de_saida>/_shell_<versao>.html <pasta_das_capturas>
Abre a página em 390, 820 e 1280 px, com a regra do tema Ipanema simulada (altura automática nas fotos),
com e sem "reduzir movimento", e grava uma folha por tamanho para você OLHAR. Tudo abaixo tem de dar certo:
gap = 0/0 em todas as fotos · sw = largura da tela (sem rolagem lateral) · semCor = 0 · video tocando · sem erros."""
import sys, os
from playwright.sync_api import sync_playwright
from PIL import Image
shell, out = os.path.abspath(sys.argv[1]), sys.argv[2].rstrip('/') + '/'; os.makedirs(out, exist_ok=True)
THEME = "img{height:auto!important;max-width:100%!important}"
Q = """()=>{const R=document.getElementById('gp-landing');const o={sw:document.documentElement.scrollWidth};
o.gap=[...R.querySelectorAll('.gp-img img,.gp-band img')].map(i=>{const a=i.getBoundingClientRect(),c=i.parentElement.getBoundingClientRect();return Math.round(c.height-a.height)+'/'+Math.round(c.width-a.width)}).join(' ');
const v=R.querySelector('.gp-band video');o.video=v?(v.paused?'PARADO':'tocando')+' '+Math.round(v.getBoundingClientRect().width)+'x'+Math.round(v.getBoundingClientRect().height):'sem video';
o.botaoVideo=R.querySelectorAll('.gp-band-tx [role=button]').length;
o.guia=R.querySelectorAll('.gp-chip').length+' medidas';
o.semCor=[...R.querySelectorAll('*')].filter(e=>e.tagName!=='SCRIPT'&&[...e.childNodes].some(n=>n.nodeType==3&&n.textContent.trim())&&!(e.getAttribute('style')||'').includes('color')).length;return o}"""
with sync_playwright() as p:
    b = p.chromium.launch()
    for red in (False, True):
        for w in (390, 820, 1280):
            cx = b.new_context(viewport={'width': w, 'height': 900}, reduced_motion='reduce' if red else 'no-preference')
            pg = cx.new_page(); er = []; pg.on('pageerror', lambda e: er.append(str(e)))
            pg.goto('file://' + shell); pg.add_style_tag(content=THEME); pg.wait_for_timeout(1200)
            pg.evaluate("document.querySelectorAll('#gp-landing .gp-mv').forEach(e=>e.classList.add('gp-in'))")
            if pg.locator('.gp-band').count(): pg.locator('.gp-band').scroll_into_view_if_needed(); pg.wait_for_timeout(2500)
            print('movimento reduzido' if red else 'normal', w, pg.evaluate(Q), 'ERROS:' if er else '', er)
            if not red:
                f = f'{out}pagina-{w}.png'; pg.screenshot(path=f, full_page=True)
                im = Image.open(f); h = im.height; cols = 4 if w < 500 else (3 if w < 1000 else 2); s = (h + cols - 1) // cols
                row = Image.new('RGB', ((w + 20) * cols, s), 'white')
                for i in range(cols): row.paste(im.crop((0, i * s, w, min(h, (i + 1) * s))), (i * (w + 20), 0))
                if row.width > 2400: row = row.resize((2400, int(row.height * 2400 / row.width)))
                row.save(f'{out}folha-{w}.png')
            cx.close()
    b.close()
print('Folhas gravadas em', out, '— abra e olhe cada uma antes de entregar.')
