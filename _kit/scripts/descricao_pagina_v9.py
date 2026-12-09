"""Descrição GINGPAI v4 (página inteiriça): seções de ponta a ponta, responsiva pela largura da coluna.
Uso: python3 build_v4.py principal|feminina"""
import base64, html, json, os, re, sys

INK = '#01010c'; MUT = '#45454f'; BLUE = '#0c0cf4'; LINE = '#e2e2e8'; WHITE = '#f4f4f4'
LG = "'League Gothic',Impact,'Arial Narrow',sans-serif"
BODY = 'font-size:clamp(19px,1.8vw,22px);font-size:clamp(19px,2cqw,21px)'
H2 = f"font-family:{LG};font-weight:400;text-transform:uppercase;letter-spacing:.4px;line-height:1.03;color:{INK};margin:0 0 10px;font-size:clamp(30px,3.6vw,44px);font-size:clamp(30px,4.4cqw,46px)"
H2BIG = f"font-family:{LG};font-weight:400;text-transform:uppercase;letter-spacing:.4px;line-height:1.0;color:{INK};margin:0 0 12px;font-size:clamp(38px,5vw,60px);font-size:clamp(38px,5.6cqw,68px)"
H2SD = f"font-family:{LG};font-weight:400;text-transform:uppercase;letter-spacing:.4px;line-height:1.02;color:{INK};margin:0 0 10px;font-size:clamp(28px,5vw,60px);font-size:clamp(28px,5.6cqw,68px)"
P = f"{BODY};line-height:1.55;color:{MUT};margin:0"
GUIA = [('6 oz', '12 a 16 cm', '1,10 a 1,50 m', '22,5 × 13 cm'), ('8 oz', '16 a 18 cm', '1,50 a 1,65 m', '26 × 15 cm'),
        ('10 oz', '18 a 20 cm', '1,65 a 1,80 m', '29 × 15,5 cm'), ('12 oz', '20 a 21 cm', '1,80 a 1,90 m', '29,5 × 16,5 cm'),
        ('14 oz', '21 a 22 cm', '1,90 a 2,00 m', '30 × 18 cm'), ('16 oz', '21 a 23 cm', 'acima de 2,00 m', '30 × 18,5 cm')]
BASE_SPEC = [('Tipo', 'Luva de boxe fechada'), ('Material externo', 'Couro PU'), ('Interior', 'Forro em três camadas'),
             ('Fecho', 'Tira de velcro larga no punho'), ('Palma', 'Tela de ventilação'), ('Pesos', '6, 8, 10, 12, 14 e 16 oz')]

PAGES = {
 'principal': dict(
    K='luva-de-boxe-muay-thai-gingpai', folder='luva-boxe-muay-thai', commit='f9a54542802bc8efb6c400365cf5ac5c8a1a8301',
    dirs=['/home/claude/gp2/final/', '/mnt/user-data/uploads/GINGPAI/Artes/luva-boxe-muay-thai-gingpai/landing/final/', '/home/claude/gp/extra/'],
    capa='/mnt/user-data/uploads/GINGPAI/Artes/luva-boxe-muay-thai-gingpai/galeria/luva-de-boxe-muay-thai-gingpai-01-capa.webp',
    out='/mnt/user-data/outputs/gingpai-luva/', ver='v9', nome='Luva de Boxe e Muay Thai GINGPAI 6 a 16 oz', tint='#f4f4f4', hi=(), offbg="'transparent'",
    lead='A <strong style="font-weight:600;color:#01010c">luva de boxe GINGPAI</strong> foi feita para quem treina de verdade: saco, aparador e sparring, no Boxe e no Muay Thai. O forro em três camadas amortece cada golpe, o velcro largo firma o punho e a tela na palma deixa a mão respirar. São seis cores e seis pesos, do 6 ao 16 oz, e o guia abaixo mostra qual é o seu.',
    hl=[('6 pesos', 'do 6 ao 16 oz'), ('3 camadas', 'de forro por dentro'), ('6 cores', 'do preto ao branco')],
    sys2=True,
    img={'b1': ('c1-treino-saco', 'Soco no saco de pancada com a luva de boxe GINGPAI preta e dourada'),
         'b2': [('d2-punho-preto-dourado', 'Tira de velcro com o selo GINGPAI no punho da luva preta e dourada'),
                ('d2-punho-preto-vermelho', 'Tira de velcro no punho da luva GINGPAI preta e vermelha'),
                ('d2-punho-branco-dourado', 'Tira de velcro no punho da luva GINGPAI branca e dourada')],
         'b3': ('c3-treino-aparador', 'Treino de aparador com a luva de boxe GINGPAI preta e dourada em guarda'),
         'b4': ('d4-palma-tela', 'Close da tela de ventilação na palma da luva GINGPAI'),
         'b5a': ('cor-preto-dourado-1x1', 'Luva de boxe GINGPAI preta e dourada vista de frente e de lado'),
         'b5b': ('cor-branco-dourado-1x1', 'Luva de boxe GINGPAI branca e dourada vista de frente e de lado'),
         'b6': ('faixa-cel', 'Luva de boxe GINGPAI preta e dourada em guarda durante o treino na academia'), 'b6pc': 'faixa-pc'},
    blocks=[('b1', 'Três camadas contra o impacto', 'O forro interno em três camadas amortece cada soco no saco e no aparador. Você treina round após round com a mão firme dentro da luva.'),
            ('b2', 'Punho firme no velcro', 'A tira larga dá a volta no punho e segura a luva no lugar.'),
            ('b3', 'Do saco ao sparring', 'É uma luva de boxe para treino do dia a dia. Serve para saco de pancada, aparador e manopla, e nos pesos maiores para o sparring, no Boxe e no Muay Thai.'),
            ('b4', 'Palma com tela', 'A tela na palma deixa o ar circular durante o treino e mantém a pegada.')],
    band=dict(mpos='50% 100%', mtop=True, pcpos='50% 50%'), fit=(),
    duo=('Seis cores, seis pesos', 'Do preto total ao branco e dourado, para quem procura uma luva de boxe masculina ou prefere cores fortes. Todas saem nos seis pesos.', 'Preto e dourado', 'Branco e dourado'),
    guia=('Tamanho da luva de boxe: como escolher',
          'O tamanho da luva de boxe é medido em onças (oz). Escolha pelo tamanho da mão e pelo tipo de treino. Esta luva veste um pouco grande: se ficar entre dois pesos, fique com o menor.',
          ['Pelo tipo de treino: luvas mais leves deixam o soco mais rápido no saco e no aparador. Luvas mais pesadas têm mais enchimento e são as mais usadas no sparring, como 14 e 16 oz.'],
          'Esta luva cobre todos os pesos da tabela.',
          '"Mão" é o comprimento do punho à ponta do dedo médio. Cada academia tem a sua regra para sparring: confirme com o seu professor.'),
    cores='Preto, preto e vermelho, preto e dourado, branco e dourado, preto e branco e branco e preto',
    faq=[('Qual o tamanho de luva de boxe ideal para mim?', 'Meça a mão do punho à ponta do dedo médio e use a tabela acima. Até 18 cm, 8 oz; de 18 a 20 cm, 10 oz; de 20 a 21 cm, 12 oz; acima de 21 cm, 14 ou 16 oz. Esta luva veste um pouco grande: na dúvida, escolha o peso menor.'),
         ('Luva de boxe serve para Muay Thai?', 'Sim. A luva de boxe GINGPAI é fechada e acolchoada, e serve para os socos no saco, no aparador e na manopla do Muay Thai, além do treino de Boxe.'),
         ('Qual a diferença entre luva de boxe de 12 oz e de 14 oz?', 'A de 14 oz tem mais enchimento, é um pouco maior (30 × 18 cm contra 29,5 × 16,5 cm) e serve para mãos a partir de 21 cm. A de 12 oz é mais leve e serve para mãos de 20 a 21 cm.'),
         ('Que luva de boxe usar no sparring?', 'No sparring, as academias costumam pedir luvas de 14 ou 16 oz, porque o enchimento maior amortece o golpe no parceiro. Confirme com o seu professor o peso que a sua academia usa.'),
         ('Qual luva de boxe comprar para começar a treinar?', 'Uma luva fechada no peso da sua mão já serve para as primeiras aulas de saco e aparador. Use a tabela de tamanho e, se for fazer sparring, prefira 14 ou 16 oz.'),
         ('Como limpar a luva de boxe?', 'Depois do treino, deixe a luva aberta e secar à sombra, com o velcro solto. Limpe por fora com pano úmido e sabão neutro. Não coloque na máquina de lavar nem no sol forte. Usar bandagem ajuda a manter o interior limpo.')]),
 'feminina': dict(
    K='luva-de-boxe-feminina-gingpai', folder='luva-boxe-feminina', commit='c36cc6701f309a81832842c941e7db996b62a616',
    dirs=['/mnt/user-data/outputs/fem/landing/final/'],
    capa='/mnt/user-data/outputs/fem/galeria/luva-de-boxe-feminina-gingpai-01-capa-rosa.webp',
    out='/mnt/user-data/outputs/fem/', ver='v7', nome='Luva de Boxe Feminina GINGPAI 6 a 16 oz', tint='#fceef3', hi=('8 oz', '10 oz'), pick=2, offbg="((q===1||q===2)?'#fff':'transparent')",
    lead='A <strong style="font-weight:600;color:#01010c">luva de boxe feminina GINGPAI</strong> é luva de treino de verdade, em rosa, lilás e verde. O forro em três camadas amortece cada golpe e o velcro largo firma o punho, no saco, no aparador e no sparring, no Boxe e no Muay Thai. O peso certo é o da sua mão, e o guia abaixo mostra qual escolher.',
    hl=[('3 cores', 'rosa, lilás e verde'), ('6 pesos', 'do 6 ao 16 oz'), ('Velcro', 'punho firme')],
    img={'b1': ('b1-treino-saco-rosa', 'Mulher treinando no saco de pancada com luva de boxe feminina GINGPAI rosa'),
         'b2': ('b2-velcro-verde-loop', 'Tira de velcro da luva de boxe feminina GINGPAI verde com o selo da marca'),
         'b3': ('b3-treino-manopla-lilas', 'Treino de manopla com luva de boxe feminina GINGPAI lilás'),
         'b4': ('b4-couro-lilas', 'Close do couro PU lilás com o grafismo branco da luva GINGPAI'),
         'b5a': ('b5-rosa', 'Par de luvas de boxe feminina GINGPAI rosa'),
         'b5b': ('b5-lilas', 'Par de luvas de boxe feminina GINGPAI lilás'),
         'b6': ('b6-faixa-treino-verde', 'Mulher em guarda com luva de boxe feminina GINGPAI verde na academia')},
    blocks=[('b1', 'Do saco ao aparador', 'Uma luva de muay thai feminina que encara o treino inteiro: combinações no saco, trabalho de manopla e, nos pesos maiores, o sparring.'),
            ('b2', 'Velcro que abraça', 'A tira larga dá a volta inteira no punho e firma a luva.'),
            ('b3', 'Três camadas por dentro', 'O forro em três camadas amortece cada golpe no aparador e no saco. Você mantém a mão firme e a atenção na técnica, round após round.'),
            ('b4', 'Couro PU por fora', 'Por fora, couro PU com o grafismo branco que marca a GINGPAI.')],
    band=dict(mpos='80% 50%', mtop=False, pcpos='50% 32%'),
    duo=('Três cores, seis pesos', 'Rosa, lilás ou verde: escolha a sua. Todas saem nos seis pesos, do 6 ao 16 oz.', 'Rosa', 'Lilás'),
    guia=('Como escolher uma luva de boxe feminina',
          'Na luva de boxe feminina, quem manda é o tamanho da mão, não o gênero. Meça do punho à ponta do dedo médio. A tabela da GINGPAI indica 8 oz para mãos de 16 a 18 cm e 10 oz para 18 a 20 cm. Esta luva veste um pouco grande: se ficar entre dois pesos, fique com o menor.',
          ['Para sparring, as academias costumam pedir 14 ou 16 oz. Confirme com o seu professor.'],
          'Esta luva sai em todos os pesos da tabela, nas três cores.', None),
    cores='Rosa, lilás e verde',
    faq=[('Como escolher uma luva de boxe feminina?', 'Escolha pelo tamanho da mão e pelo tipo de treino. Meça do punho à ponta do dedo médio: até 18 cm, 8 oz; de 18 a 20 cm, 10 oz; de 20 a 21 cm, 12 oz. Para sparring, a maioria das academias pede 14 ou 16 oz.'),
         ('Luva de boxe feminina é diferente da masculina?', 'Neste modelo, não. A luva GINGPAI é a mesma, unissex, e o que muda é a cor. O peso você escolhe pelo tamanho da mão, como em qualquer luva de boxe.'),
         ('Luva de boxe feminina de 12 oz serve para mim?', 'Serve se a sua mão mede de 20 a 21 cm do punho à ponta do dedo médio. Com a mão menor, a de 10 oz fica mais justa. Esta luva veste um pouco grande, então na dúvida fique com o peso menor.'),
         ('Luva de muay thai feminina serve para boxe?', 'Sim. A luva GINGPAI é fechada e acolchoada e serve para o treino de saco, aparador e manopla nas duas modalidades.'),
         ('Que peso de luva usar no sparring?', 'As academias costumam pedir 14 ou 16 oz no sparring, porque o enchimento maior amortece o golpe na parceira ou no parceiro. Confirme a regra da sua academia com o professor.'),
         ('Como limpar a luva de boxe?', 'Depois do treino, abra o velcro e deixe a luva secar à sombra. Por fora, passe pano úmido com sabão neutro. Não lave na máquina nem deixe no sol forte. A bandagem por baixo ajuda a manter o interior limpo.')]),
}

C = PAGES[sys.argv[1]]
K = C['K']; TINT = C['tint']; OUT = C['out']

# script: parte da v3, com layout por largura da coluna e página de ponta a ponta
_v3 = open('/home/claude/gp/build_v3.py').read()
_a = _v3.index('SCRIPT = r"""') + len('SCRIPT = r"""'); SCRIPT = _v3[_a:_v3.index('"""', _a)]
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
         "#gp-landing .gp-split>.gp-fit{max-width:360px;width:100%;justify-self:center}#gp-landing .gp-split>.gp-fit img{aspect-ratio:3/4!important}#gp-landing .gp-seg{grid-template-columns:repeat(6,1fr)!important}#gp-landing .gp-duo{max-width:760px}#gp-landing .gp-hl{max-width:620px}}'+")
SCRIPT = SCRIPT[:_a] + PCCSS + SCRIPT[_b:]
FIT = ("function fit(){R.style.marginLeft='0px';R.style.width='auto';var r=R.getBoundingClientRect(),vw=document.documentElement.clientWidth,rg=vw-r.right;"
       "if(r.left>1&&Math.abs(r.left-rg)<8&&r.width>=vw*.5){R.style.marginLeft=(-r.left)+'px';R.style.width=vw+'px';}}fit();window.addEventListener('resize',fit);\n")
assert "document.head.appendChild(s);\nvar els" in SCRIPT
SEQ = ("var bi=R.querySelector('.gp-band img[data-pc]');if(bi){var bsw=function(){var u=R.getBoundingClientRect().width>=720?bi.getAttribute('data-pc'):bi.getAttribute('data-m');if(bi.getAttribute('src')!==u)bi.setAttribute('src',u);};bsw();window.addEventListener('resize',bsw);}\n"
       "var sq=R.querySelectorAll('.gp-sq');if(sq.length>1&&!(window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches)){var qi=0;setInterval(function(){sq[qi].style.opacity=0;qi=(qi+1)%sq.length;sq[qi].style.opacity=1;},2800);}\n")
SCRIPT = SCRIPT.replace("document.head.appendChild(s);\nvar els", "document.head.appendChild(s);\n" + FIT + SEQ + "var els", 1)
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
        v = C['img'][key]; seq = v if isinstance(v, list) else [v]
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

    o += [block(0), block(1), block(2)]
    # faixa com foto e frase
    b = C['band']; f6, alt6 = C['img']['b6']
    grad = ('justify-content:flex-start;padding:26px 18px;background:linear-gradient(180deg,rgba(1,1,12,.86) 0%,rgba(1,1,12,.55) 34%,rgba(1,1,12,0) 58%)' if b['mtop']
            else 'justify-content:flex-end;padding:26px 18px;background:linear-gradient(0deg,rgba(1,1,12,.9) 0%,rgba(1,1,12,.6) 30%,rgba(1,1,12,0) 55%)')
    o.append(f'<div class="gp-band" style="position:relative;overflow:hidden;background:{INK};display:grid">'
             f'<img src="{src_fn(K + "-" + f6 + ".webp")}" alt="{html.escape(alt6)}" {(' data-m="' + src_fn(K + "-" + f6 + ".webp") + '" data-pc="' + src_fn(K + "-" + C["img"]["b6pc"] + ".webp") + '"') if S2 else ''} loading="lazy" width="1485" style="grid-area:1/1;align-self:stretch;justify-self:stretch;width:100%;height:auto;aspect-ratio:{'2/3' if S2 else '4/5'};display:block;margin:0;object-fit:cover;object-position:{b["mpos"]}">'
             f'<div class="gp-band-tx" style="grid-area:1/1;position:relative;z-index:1;display:flex;flex-direction:column;{grad}">'
             f'<p class="gp-mv" style="font-family:{LG};text-transform:uppercase;font-size:clamp(40px,5vw,60px);font-size:clamp(44px,6.2cqw,88px);line-height:.98;letter-spacing:.4px;color:{WHITE};margin:0">Equipamento certo,<br>treino de verdade.</p>'
             f'<p class="gp-mv" style="font-size:16px;line-height:1.5;color:{WHITE};margin:12px 0 0;max-width:34ch">Boxe e Muay Thai para quem está começando, para quem já treina e para quem está evoluindo.</p></div></div>')
    o.append(block(3))
    # cores
    t5, p5, c1, c2 = C['duo']
    def fig(key, cap):
        return (f'<figure style="margin:0;flex:1 1 0;min-width:0">{im(key, ar="1/1", bg=("transparent" if S2 else "#fff"), blend=bool(S2))}'
                f'<figcaption style="font-size:15px;font-weight:600;color:{INK};margin-top:6px">{cap}</figcaption></figure>')
    o.append(sec(f'<div class="gp-mv"><h2 style="{H2}">{t5}</h2><p style="{P}">{p5}</p></div>'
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
        f'<span style="{val};flex:1 1 150px"><span style="{lab}">Mão </span>{b_}</span>'
        f'<span style="{val};flex:1 1 150px"><span style="{lab}">Altura </span>{c_}</span>'
        f'<span style="{val};flex:1 1 150px"><span style="{lab}">Luva </span>{d_}</span></div></div>' for a, b_, c_, d_ in GUIA)
    g = (f'<h2 class="gp-mv" style="{H2}">{gt}</h2><p style="{P};margin:0 0 16px">{gi}</p>'
         f'<div class="gp-rows" style="border-top:3px solid {INK}">{rows}</div>'
         + ''.join(f'<p style="font-size:17px;line-height:1.5;color:{MUT};margin:14px 0 0">{x}</p>' for x in gtail)
         + f'<p style="font-size:17px;line-height:1.5;font-weight:600;color:{BLUE};margin:10px 0 0">{gcover}</p>'
         + (f'<p style="font-size:14px;line-height:1.5;color:#5a5a66;margin:8px 0 0">{gnote}</p>' if gnote else ''))
    o.append(sec(g, TINT, 820))
    # especificações e dúvidas
    spec = BASE_SPEC + [('Cores', C['cores']), ('Na caixa', '1 par')]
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
            return 'data:image/webp;base64,' + base64.b64encode(open(d + f, 'rb').read()).decode()
    raise FileNotFoundError(f)

final = build(lambda f: f'https://cdn.jsdelivr.net/gh/JotaJunior10/gingpai-imagens@{C["commit"]}/{C["folder"]}/descricao/{f}')
open(OUT + f'{K}-codigo-nuvemshop-FINAL-{C["ver"]}.html', 'w').write(final)
prev = build(b64)
capa = 'data:image/webp;base64,' + base64.b64encode(open(C['capa'], 'rb').read()).decode()
FONT = base64.b64encode(open('/mnt/user-data/uploads/GINGPAI/Artes/_fontes/LeagueGothic.ttf', 'rb').read()).decode()
shell = f"""<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<style>@font-face{{font-family:"League Gothic";src:url(data:font/ttf;base64,{FONT}) format("truetype")}}body{{margin:0;background:#f3f3f3;font-family:Inter,system-ui,sans-serif}}.t{{color:#8a8a96;font-size:12px;text-align:center}}
.col{{max-width:900px;margin:0 auto;padding:0 20px}}.top{{display:flex;flex-wrap:wrap;gap:16px}}.top>div{{flex:1 1 300px}}</style></head><body>
<div class="t" style="height:52px;display:flex;align-items:center;justify-content:center;background:#fff">Cabeçalho da loja (tema)</div>
<div class="col"><div class="top" style="padding:16px 0"><div style="background:#fff"><img src="{capa}" alt="" style="width:100%;display:block;max-width:520px;margin:0 auto"></div>
<div class="t" style="padding:18px;text-align:left"><div style="font-size:21px;color:#01010c;font-weight:600;line-height:1.25">{C['nome']}</div>
<div style="font-size:12px">Nome do produto (H1 do tema)</div><div style="font-size:22px;color:#01010c;margin:8px 0">R$ —</div>
<form class="js-product-form" onsubmit="return false"><select style="font-size:16px;padding:8px;margin:0 0 10px;width:100%"><option>Peso: 12 oz</option></select>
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
print('ok', sys.argv[1], len(final))
