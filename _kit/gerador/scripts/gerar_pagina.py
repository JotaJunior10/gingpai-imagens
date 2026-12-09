"""Gerador da descrição de produto GINGPAI (padrão aprovado em 09/12/2026).
Uso: python3 gerar_pagina.py <config.json> <pasta_de_saida> <pasta_de_midia>[,<outra>] [versao]
Gera o código FINAL para colar na Nuvemshop, a prévia navegável e o arquivo _shell para conferência."""
import base64, html, json, os, re, sys

INK = '#01010c'; MUT = '#45454f'; BLUE = '#0c0cf4'; LINE = '#e2e2e8'; WHITE = '#f4f4f4'
LG = "'League Gothic',Impact,'Arial Narrow',sans-serif"
BODY = 'font-size:clamp(19px,1.8vw,22px);font-size:clamp(19px,2cqw,21px)'
H2 = f"font-family:{LG};font-weight:400;text-transform:uppercase;letter-spacing:.4px;line-height:1.03;color:{INK};margin:0 0 10px;font-size:clamp(30px,3.6vw,44px);font-size:clamp(30px,4.4cqw,46px)"
H2BIG = f"font-family:{LG};font-weight:400;text-transform:uppercase;letter-spacing:.4px;line-height:1.0;color:{INK};margin:0 0 12px;font-size:clamp(38px,5vw,60px);font-size:clamp(38px,5.6cqw,68px)"
H2SD = f"font-family:{LG};font-weight:400;text-transform:uppercase;letter-spacing:.4px;line-height:1.02;color:{INK};margin:0 0 10px;font-size:clamp(28px,5vw,60px);font-size:clamp(28px,5.6cqw,68px)"
P = f"{BODY};line-height:1.55;color:{MUT};margin:0"

if len(sys.argv) < 4:
    sys.exit('Uso: python3 gerar_pagina.py <config.json> <pasta_de_saida> <pasta_de_midia>[,<outra_pasta>] [versao]')
HERE = os.path.dirname(os.path.abspath(__file__))
C = json.load(open(sys.argv[1], encoding='utf-8'))
C.setdefault('sys2', True); C.setdefault('nocores', True); C.setdefault('fit', []); C.setdefault('duo', ['', '', '', ''])
C['hi'] = C.get('destacadas', []); C['pick'] = C.get('marcada', 0); C.setdefault('offbg', "'transparent'")
C['nob4'] = len(C['blocks']) < 4
C['dirs'] = [d.rstrip('/') + '/' for d in sys.argv[3].split(',')]; C['ver'] = sys.argv[4] if len(sys.argv) > 4 else 'v1'
GUIA = [tuple(r) for r in C['tabela']]; R1, R2, R3 = C.get('rotulos', ['Mão', 'Altura', 'Luva'])
K = C['K']; TINT = C['tint']; OUT = sys.argv[2].rstrip('/') + '/'; os.makedirs(OUT, exist_ok=True)

# script: parte da v3, com layout por largura da coluna e página de ponta a ponta
SCRIPT = open(os.path.join(HERE, 'script_base.txt'), encoding='utf-8').read()
_a = SCRIPT.index("'@media (min-width:760px){"); _b = SCRIPT.index("\n", _a)
PCCSS = ("'@container gp (min-width:720px){#gp-landing .gp-sec{padding:64px 7%!important}"
         "#gp-landing .gp-split{display:grid!important;grid-template-columns:1fr 1fr;align-items:center;gap:0 6%!important;padding:60px 7%!important}"
         "#gp-landing .gp-split>.gp-img{flex:none!important}#gp-landing .gp-split>.gp-img img{aspect-ratio:" + ("3/2" if C.get('sys2') else "4/3") + "!important}"
         + ("#gp-landing .gp-sd>.gp-img{max-width:400px;width:100%;justify-self:center}#gp-landing .gp-sd>.gp-img img{aspect-ratio:4/5!important}" if C.get('sys2') else "") +
         "#gp-landing .gp-split.gp-rev>.gp-img{order:2}"
         "#gp-landing .gp-tx{padding:0!important;align-self:center}"
         "#gp-landing .gp-sd .gp-tx p{font-size:clamp(19px,2cqw,21px)!important}"
         "#gp-landing .gp-band img{aspect-ratio:21/9!important;object-position:" + C['band']['pcpos'] + "!important}"
         "#gp-landing .gp-band-tx{justify-content:center!important;width:62%;box-sizing:border-box;padding:44px 7%!important;background:linear-gradient(90deg,rgba(1,1,12,.9) 0%,rgba(1,1,12,.6) 60%,rgba(1,1,12,0) 100%)!important}"
         "#gp-landing .gp-split>.gp-fit{max-width:360px;width:100%;justify-self:center}#gp-landing .gp-split>.gp-fit img{aspect-ratio:3/4!important}#gp-landing .gp-seg{grid-template-columns:repeat(6,1fr)!important}#gp-landing .gp-ft{grid-template-columns:repeat(4,1fr)!important;gap:0 22px!important}#gp-landing .gp-duo{max-width:760px}#gp-landing .gp-hl{max-width:620px}}'+")
SCRIPT = SCRIPT[:_a] + PCCSS + SCRIPT[_b:]
FIT = ("function fit(){R.style.marginLeft='0px';R.style.width='auto';var r=R.getBoundingClientRect(),vw=document.documentElement.clientWidth,rg=vw-r.right;"
       "if(r.left>1&&Math.abs(r.left-rg)<8&&r.width>=vw*.5){R.style.marginLeft=(-r.left)+'px';R.style.width=vw+'px';}}fit();window.addEventListener('resize',fit);\n")
assert "document.head.appendChild(s);\nvar els" in SCRIPT
SEQ = ("var bi=R.querySelector('.gp-band img[data-pc]');if(bi){var bsw=function(){var u=R.getBoundingClientRect().width>=720?bi.getAttribute('data-pc'):bi.getAttribute('data-m');if(bi.getAttribute('src')!==u)bi.setAttribute('src',u);};bsw();window.addEventListener('resize',bsw);}\n"
       "var sq=R.querySelectorAll('.gp-sq');if(sq.length>1&&!(window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches)){var qi=0;setInterval(function(){sq[qi].style.opacity=0;qi=(qi+1)%sq.length;sq[qi].style.opacity=1;},2800);}\n")
VID = ("var bv=R.querySelector('.gp-band img[data-vpc]');if(bv){var mkv=function(){var v=document.createElement('video');v.muted=true;v.loop=true;v.playsInline=true;v.setAttribute('muted','');v.setAttribute('playsinline','');v.setAttribute('aria-hidden','true');v.preload='auto';v.style.cssText='grid-area:1/1;align-self:stretch;justify-self:stretch;width:100%;height:100%;min-height:0;object-fit:cover;display:block;opacity:0;transition:opacity .8s ease;pointer-events:none';v.src=R.getBoundingClientRect().width>=720?bv.getAttribute('data-vpc'):bv.getAttribute('data-vm');v.addEventListener('playing',function(){v.style.opacity=1;});bv.parentNode.insertBefore(v,bv.nextSibling);var pr=v.play();if(pr&&pr.catch)pr.catch(function(){if(v.parentNode)v.parentNode.removeChild(v);if(window.gpBtn)window.gpBtn();});};"
       "var rmo=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches;"
       "var gpB=0;window.gpBtn=function(){if(gpB)return;gpB=1;window.gpBtn=null;var pb=document.createElement('span');pb.setAttribute('role','button');pb.setAttribute('tabindex','0');pb.style.cssText='display:inline-flex;align-items:center;align-self:flex-start;gap:10px;margin:16px 0 0;padding:11px 18px;border:2px solid #f4f4f4;border-radius:6px;font-family:\\'League Gothic\\',Impact,sans-serif;font-size:22px;line-height:1;letter-spacing:.6px;text-transform:uppercase;color:#f4f4f4;cursor:pointer;user-select:none';pb.innerHTML='<span style=\"display:inline-block;width:0;height:0;border-left:13px solid #f4f4f4;border-top:8px solid transparent;border-bottom:8px solid transparent\"></span><span style=\"color:#f4f4f4\">Ver o vídeo</span>';var go=function(e){if(e.type==='keydown'&&e.key!=='Enter'&&e.key!==' ')return;e.preventDefault();pb.style.display='none';mkv();};pb.addEventListener('click',go);pb.addEventListener('keydown',go);R.querySelector('.gp-band-tx').appendChild(pb);};"
       "if(!('IntersectionObserver' in window)){mkv();}else{var vo=new IntersectionObserver(function(es){if(!es[0].isIntersecting)return;vo.disconnect();mkv();},{rootMargin:'300px'});vo.observe(bv);}}\n")
SCRIPT = SCRIPT.replace("document.head.appendChild(s);\nvar els", "document.head.appendChild(s);\n" + FIT + SEQ + VID + "var els", 1)
assert "oz[q].style.background=on?'#ececfe':'transparent';" in SCRIPT
SCRIPT = SCRIPT.replace("oz[q].style.background=on?'#ececfe':'transparent';", "oz[q].style.background=on?'#ececfe':" + C['offbg'] + ";")
SCRIPT = SCRIPT.replace("var els=R.querySelectorAll('.gp-mv,.gp-guide');", "var els=R.querySelectorAll('.gp-mv');")

def _r(a, b):
    global SCRIPT
    assert SCRIPT.count(a) == 1, a
    SCRIPT = SCRIPT.replace(a, b)
DEF = C.get('pick', 3)
_r('<p style="font-size:15px;font-weight:600;letter-spacing:.4px;text-transform:uppercase;color:#01010c;margin:0 0 10px">Qual o comprimento da sua mão?</p><div style="display:flex;flex-wrap:wrap;gap:8px">',
   '<div style="display:flex;justify-content:space-between;align-items:baseline;gap:12px;max-width:640px;margin:0 0 8px"><span style="font-size:13px;font-weight:700;letter-spacing:.8px;text-transform:uppercase;white-space:nowrap;color:#01010c">Comprimento da sua mão</span><span style="font-size:13px;color:#5a5a66">Selecione</span></div>'
   '<div class="gp-seg" role="group" style="display:grid;grid-template-columns:repeat(3,1fr);max-width:640px;border:1px solid #01010c;border-radius:4px;overflow:hidden;background:#fff">')
_r('style="display:inline-flex;align-items:center;min-height:44px;padding:0 14px;border:2px solid #01010c;border-radius:6px;font-size:15px;font-weight:600;color:#01010c;background:#fff;cursor:pointer;user-select:none">',
   'style="display:flex;align-items:center;justify-content:center;min-height:48px;padding:0 4px;font-size:15px;font-weight:600;white-space:nowrap;color:#01010c;background:#fff;box-shadow:inset -1px -1px 0 rgba(1,1,12,.16);cursor:pointer;user-select:none;-webkit-tap-highlight-color:transparent;transition:background .18s,color .18s">')
_r('<p class="gp-res" aria-live="polite" style="font-size:17px;line-height:1.45;color:#45454f;margin:12px 0 0;min-height:52px">Toque em uma medida para ver o seu peso.</p>',
   '<p class="gp-res" aria-live="polite" style="font-size:16px;line-height:1.3;color:#45454f;margin:14px 0 0;max-width:640px;display:flex;align-items:center;flex-wrap:wrap;gap:2px 12px;padding:0 0 0 14px;border-left:4px solid #0c0cf4">Selecione a sua medida.</p>')
_r("ch[q].style.borderColor=on?'#0c0cf4':'#01010c';", "")
_r("rs.innerHTML='<span style=\"color:#45454f\">Seu peso: </span><b style=\"font-family:\\'League Gothic\\',Impact,sans-serif;font-weight:400;font-size:40px;line-height:1;color:#0c0cf4;text-transform:uppercase;vertical-align:-4px\">'+OZ[k]+'</b><span style=\"color:#45454f\"> · luva de '+LV[k]+'</span>';};",
   "rs.innerHTML='<b style=\"font-family:\\'League Gothic\\',Impact,sans-serif;font-weight:400;font-size:46px;line-height:1;color:#0c0cf4;text-transform:uppercase\">'+OZ[k]+'</b><span style=\"color:#45454f\">para mão de '+LB[k]+'<br><span style=\"font-size:14px;color:#5a5a66\">Luva de '+LV[k]+'</span></span>';};")
_r("if(e.key==='Enter'||e.key===' '){e.preventDefault();pick(k);}});})(z);}", "if(e.key==='Enter'||e.key===' '){e.preventDefault();pick(k);}});})(z);pick(%d);}" % DEF)


def build(src_fn):
    def im(key, extra_cls='', style='', ar='4/3', bg='#e9e9ee', blend=False):
        v = C['img'][key]; seq = v if isinstance(v[0], (list, tuple)) else [v]
        mb = ';mix-blend-mode:multiply' if blend else ''
        tags = ''.join(
            f'<img{" class=gp-sq" if len(seq) > 1 else ""} src="{src_fn(K + "-" + f + ".webp")}" alt="{html.escape(alt)}" loading="lazy" width="900" '
            f'style="grid-area:1/1;align-self:stretch;justify-self:stretch;width:100%;height:auto;aspect-ratio:{ar};object-fit:cover;display:block;margin:0{mb}'
            + (f';opacity:{1 if j == 0 else 0};transition:opacity 1s ease' if len(seq) > 1 else '') + '">'
            for j, (f, alt) in enumerate(seq))
        return f'<div class="gp-img gp-mv{extra_cls}" style="display:grid;overflow:hidden;background:{bg};{style}">{tags}</div>'
    S2 = C.get('sys2')

    def num(n):
        return (f'<span style="display:inline-block;font-family:{LG};font-size:clamp(46px,6vw,76px);font-size:clamp(46px,7cqw,80px);line-height:.9;color:{BLUE};'
                f'border-bottom:3px solid {INK};padding:0 2px 6px 0;margin:0 0 12px">{n}</span><br>')

    def sec(inner, bg, maxw=1080):
        return f'<div class="gp-sec" style="background:{bg};padding:32px 18px"><div style="max-width:{maxw}px;margin:0 auto">{inner}</div></div>'

    o = [f'<div id="gp-landing" style="container-type:inline-size;container-name:gp;font-family:Inter,system-ui,-apple-system,sans-serif;color:{INK};background:#fff;margin:0;padding:0;overflow:hidden">',
         '<link href="https://fonts.googleapis.com/css2?family=League+Gothic&display=swap" rel="stylesheet">']
    # abertura
    hl = '<div class="gp-hl" style="display:flex;gap:8px;margin:20px 0 0">' + ''.join(
        f'<div class="gp-mv" style="flex:1 1 0;min-width:0;background:{TINT};border-radius:8px;padding:12px 4px;text-align:center;font-size:15px;line-height:1.3;color:{MUT}">'
        f'<b style="display:block;font-family:{LG};font-weight:400;font-size:clamp(26px,3vw,30px);line-height:1;color:{BLUE};text-transform:uppercase;margin:0 0 4px">{a}</b>{b}</div>'
        for a, b in C['hl']) + '</div>'
    o.append(sec(f'<p class="gp-mv" style="{BODY};line-height:1.55;color:{INK};margin:0;max-width:62ch">{C["lead"]}</p>{hl}', '#fff'))

    def block(i):
        key, title, text = C['blocks'][i]
        n = f'0{i + 1}'; rev = i in (1, 3); bg = TINT if i in (0, 2) else ('#fff' if i == 1 else TINT)
        if i in (0, 2):  # grande: foto em cima no celular
            return (f'<div class="gp-split{" gp-rev" if rev else ""}" style="background:{bg}">{im(key, ar="3/2" if S2 else "4/3")}'
                    f'<div class="gp-tx gp-mv" style="padding:26px 18px 36px">{num(n)}<h2 style="{H2BIG}">{title}</h2><p style="{P}">{text}</p></div></div>')
        d = 'row-reverse' if i == 3 else 'row'
        return (f'<div class="gp-split gp-sd{" gp-rev" if rev else ""}" style="display:flex;flex-direction:{d};align-items:center;gap:16px;padding:30px 18px;background:{bg}">'
                f'{im(key, extra_cls=(" gp-fit" if key in C.get("fit", ()) else ""), style="flex:0 0 42%", ar="4/5" if S2 else "3/4", bg=("transparent" if S2 else "#e9e9ee"), blend=bool(S2 and i == 1))}'
                f'<div class="gp-tx gp-mv" style="flex:1 1 0;min-width:0;padding:0;align-self:center">{num(n)}<h2 style="{H2SD}">{title}</h2>'
                f'<p style="font-size:16px;line-height:1.5;color:{MUT};margin:0">{text}</p></div></div>')

    if C.get('feat'):
        ft, items = C['feat']
        cards = ''.join(
            f'<div class="gp-mv" style="min-width:0"><div style="display:grid;overflow:hidden;background:{INK}"><img src="{src_fn(K + "-" + f + ".webp")}" alt="{html.escape(alt)}" loading="lazy" width="640" '
            f'style="grid-area:1/1;width:100%;height:auto;aspect-ratio:1/1;object-fit:cover;display:block;margin:0"></div>'
            f'<h3 style="font-family:{LG};font-weight:400;text-transform:uppercase;font-size:clamp(22px,2.4cqw,28px);line-height:1.05;letter-spacing:.3px;color:{INK};margin:12px 0 4px;padding:0 0 0 10px;border-left:4px solid {BLUE}">{t}</h3>'
            f'<p style="font-size:15px;line-height:1.45;color:{MUT};margin:0">{d}</p></div>' for f, t, d, alt in items)
        o.append(sec(f'<h2 class="gp-mv" style="{H2}">{ft}</h2><div class="gp-ft" style="display:grid;grid-template-columns:1fr 1fr;gap:22px 14px;margin-top:16px">{cards}</div>', TINT))
    o += [block(0), block(1), block(2)]
    # faixa com foto e frase
    b = C['band']; f6, alt6 = C['img']['b6']
    grad = ('justify-content:flex-start;padding:26px 18px;background:linear-gradient(180deg,rgba(1,1,12,.86) 0%,rgba(1,1,12,.55) 34%,rgba(1,1,12,0) 58%)' if b['mtop']
            else 'justify-content:flex-end;padding:26px 18px;background:linear-gradient(0deg,rgba(1,1,12,.9) 0%,rgba(1,1,12,.6) 30%,rgba(1,1,12,0) 55%)')
    o.append(f'<div class="gp-band" style="position:relative;overflow:hidden;background:{INK};display:grid">'
             f'<img src="{src_fn(K + "-" + f6 + ".webp")}" alt="{html.escape(alt6)}" {(' data-m="' + src_fn(K + "-" + f6 + ".webp") + '" data-pc="' + src_fn(K + "-" + C["img"]["b6pc"] + ".webp") + '" data-vm="' + src_fn(K + "-video-cel.mp4") + '" data-vpc="' + src_fn(K + "-video-pc.mp4") + '"') if S2 else ''} loading="lazy" width="1485" style="grid-area:1/1;align-self:stretch;justify-self:stretch;width:100%;height:auto;aspect-ratio:{'2/3' if S2 else '4/5'};display:block;margin:0;object-fit:cover;object-position:{b["mpos"]}">'
             f'<div class="gp-band-tx" style="grid-area:1/1;position:relative;z-index:1;display:flex;flex-direction:column;{grad}">'
             f'<p class="gp-mv" style="font-family:{LG};text-transform:uppercase;font-size:clamp(40px,5vw,60px);font-size:clamp(44px,6.2cqw,88px);line-height:.98;letter-spacing:.4px;color:{WHITE};margin:0">Equipamento certo,<br>treino de verdade.</p>'
             f'<p class="gp-mv" style="font-size:16px;line-height:1.5;color:{WHITE};margin:12px 0 0;max-width:34ch">Boxe e Muay Thai para quem está começando, para quem já treina e para quem está evoluindo.</p></div></div>')
    if not C.get('nob4'): o.append(block(3))
    # cores
    t5, p5, c1, c2 = C['duo']
    def fig(key, cap):
        return (f'<figure style="margin:0;flex:1 1 0;min-width:0">{im(key, ar="1/1", bg=("transparent" if S2 else "#fff"), blend=bool(S2))}'
                f'<figcaption style="font-size:15px;font-weight:600;color:{INK};margin-top:6px">{cap}</figcaption></figure>')
    if not C.get('nocores'): o.append(sec(f'<div class="gp-mv"><h2 style="{H2}">{t5}</h2><p style="{P}">{p5}</p></div>'
                 f'<div class="gp-duo" style="display:flex;gap:12px;margin-top:14px">{fig("b5a", c1)}{fig("b5b", c2)}</div>', '#fff'))
    # guia
    gt, gi, gtail, gcover, gnote = C['guia']
    lab = "font-size:13px;font-weight:600;letter-spacing:.4px;text-transform:uppercase;color:#5a5a66"
    val = f"font-size:16px;color:{INK}"
    rows = ''.join(
        f'<div class="gp-oz" style="display:flex;align-items:center;gap:14px;padding:12px 10px;border-bottom:1px solid rgba(1,1,12,.12);transition:background .25s;'
        + (f'background:#fff;box-shadow:inset 5px 0 0 {BLUE}' if a in C['hi'] else 'background:transparent') + '">'
        f'<div style="flex:0 0 78px;font-family:{LG};font-size:34px;line-height:1;color:{BLUE}">{a.upper()}</div>'
        f'<div style="flex:1 1 0;min-width:0;display:flex;flex-wrap:wrap;gap:2px 18px">'
        f'<span style="{val};flex:1 1 150px"><span style="{lab}">{R1} </span>{b_}</span>'
        f'<span style="{val};flex:1 1 150px"><span style="{lab}">{R2} </span>{c_}</span>'
        f'<span style="{val};flex:1 1 150px"><span style="{lab}">{R3} </span>{d_}</span></div></div>' for a, b_, c_, d_ in GUIA)
    g = (f'<h2 class="gp-mv" style="{H2}">{gt}</h2><p style="{P};margin:0 0 16px">{gi}</p>'
         f'<div class="gp-rows" style="border-top:3px solid {INK}">{rows}</div>'
         + ''.join(f'<p style="font-size:17px;line-height:1.5;color:{MUT};margin:14px 0 0">{x}</p>' for x in gtail)
         + f'<p style="font-size:17px;line-height:1.5;font-weight:600;color:{BLUE};margin:10px 0 0">{gcover}</p>'
         + (f'<p style="font-size:14px;line-height:1.5;color:#5a5a66;margin:8px 0 0">{gnote}</p>' if gnote else ''))
    o.append(sec(g, TINT, 820))
    # especificações e dúvidas
    spec = C['spec']
    s = (f'<h2 style="{H2}">Especificações</h2><table style="width:100%;border-collapse:collapse;margin:0 0 34px">' + ''.join(
        f'<tr><td style="padding:10px 12px 10px 0;border-bottom:1px solid {LINE};font-size:17px;color:#5a5a66;width:38%;vertical-align:top">{a}</td>'
        f'<td style="padding:10px 0;border-bottom:1px solid {LINE};font-size:17px;color:{INK}">{b_}</td></tr>' for a, b_ in spec) + '</table>'
        f'<h2 style="{H2}">Dúvidas frequentes</h2>' + ''.join(
        f'<details style="border-bottom:1px solid {LINE};padding:14px 0">'
        f'<summary style="font-weight:600;font-size:clamp(18px,1.7vw,22px);font-size:clamp(18px,2cqw,21px);line-height:1.4;color:{INK};cursor:pointer;list-style:none;display:flex;justify-content:space-between;gap:12px">'
        f'<span style="color:{INK}">{q}</span><span class="gp-plus" style="color:{BLUE};font-size:24px;line-height:1">+</span></summary>'
        f'<p style="font-size:clamp(18px,1.7vw,21px);font-size:clamp(18px,2cqw,20px);line-height:1.55;color:{MUT};margin:10px 0 0">{a}</p></details>' for q, a in C['faq']))
    o.append(sec(s, '#fff', 820))
    o.append(SCRIPT)
    o.append('</div>')
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in C['faq']]}
    o.append('<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>')
    return '\n'.join(o)


def b64(f):
    for d in C['dirs']:
        if os.path.exists(d + f):
            return ('data:video/mp4;base64,' if f.endswith('.mp4') else 'data:image/webp;base64,') + base64.b64encode(open(d + f, 'rb').read()).decode()
    raise FileNotFoundError(f)

final = build(lambda f: f'https://cdn.jsdelivr.net/gh/JotaJunior10/gingpai-imagens@{C["commit"]}/{C["folder"]}/descricao/{f}')
open(OUT + f'{K}-codigo-nuvemshop-FINAL-{C["ver"]}.html', 'w').write(final)
prev = build(b64)
capa = b64(C['capa'])
FONT = base64.b64encode(open(os.path.join(HERE, '..', 'assets', 'LeagueGothic.ttf'), 'rb').read()).decode()
shell = f"""<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<style>@font-face{{font-family:"League Gothic";src:url(data:font/ttf;base64,{FONT}) format("truetype")}}body{{margin:0;background:#f3f3f3;font-family:Inter,system-ui,sans-serif}}.t{{color:#8a8a96;font-size:12px;text-align:center}}
.col{{max-width:900px;margin:0 auto;padding:0 20px}}.top{{display:flex;flex-wrap:wrap;gap:16px}}.top>div{{flex:1 1 300px}}</style></head><body>
<div class="t" style="height:52px;display:flex;align-items:center;justify-content:center;background:#fff">Cabeçalho da loja (tema)</div>
<div class="col"><div class="top" style="padding:16px 0"><div style="background:#fff"><img src="{capa}" alt="" style="width:100%;display:block;max-width:520px;margin:0 auto"></div>
<div class="t" style="padding:18px;text-align:left"><div style="font-size:21px;color:#01010c;font-weight:600;line-height:1.25">{C['nome']}</div>
<div style="font-size:12px">Nome do produto (H1 do tema)</div><div style="font-size:22px;color:#01010c;margin:8px 0">R$ —</div>
<form class="js-product-form" onsubmit="return false"><select style="font-size:16px;padding:8px;margin:0 0 10px;width:100%"><option>{C.get('variacao_previa', 'Variação')}</option></select>
<button class="js-addtocart" style="width:100%;background:#0c0cf4;color:#fff;border:0;border-radius:8px;padding:13px;font-size:16px">Comprar</button></form></div></div>
{prev}</div>
<div class="t" style="height:300px;display:flex;align-items:center;justify-content:center">Avaliações, relacionados e rodapé (tema)</div>
</body></html>"""
open(OUT + f'_shell_{C["ver"]}.html', 'w').write(shell)
srcdoc = html.escape(shell, quote=True)
open(OUT + f'previa-{K}-{C["ver"]}.html', 'w').write(f"""<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Prévia — {C['nome']}</title>
<style>body{{margin:0;background:#dcdce2;font-family:system-ui,sans-serif}}.bar{{display:flex;gap:10px;justify-content:center;padding:14px;flex-wrap:wrap}}
button{{font:500 14px system-ui;padding:10px 18px;border-radius:999px;border:1px solid #c9c9d2;background:#fff;color:#01010c;cursor:pointer;min-height:44px}}
button[aria-pressed=true]{{background:#01010c;color:#fff}}iframe{{display:block;margin:0 auto 40px;border:10px solid #01010c;border-radius:30px;background:#fff;height:85vh;width:390px;max-width:100%;transition:width .3s}}
iframe.d{{width:1280px;border-radius:12px;border-width:6px}}p{{text-align:center;color:#5a5a66;font-size:13px;margin:0 0 10px}}</style></head><body>
<div class="bar"><button id="m" aria-pressed="true">Celular</button><button id="d" aria-pressed="false">Computador</button></div>
<p>Prévia da descrição · topo e rodapé cinza = tema da Nuvemshop</p>
<iframe id="f" title="Prévia da página" srcdoc="{srcdoc}"></iframe>
<script>var f=document.getElementById('f'),m=document.getElementById('m'),d=document.getElementById('d');
m.onclick=function(){{f.classList.remove('d');m.setAttribute('aria-pressed','true');d.setAttribute('aria-pressed','false')}};
d.onclick=function(){{f.classList.add('d');d.setAttribute('aria-pressed','true');m.setAttribute('aria-pressed','false')}};</script></body></html>""")
print('ok', K, C['ver'], len(final), 'caracteres ·', OUT)
