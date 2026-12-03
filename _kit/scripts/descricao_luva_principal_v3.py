"""Monta a descrição GINGPAI (landing leve) da luva de boxe.
Gera: codigo (RASCUNHO, imagens por nome de arquivo) e PREVIA (imagens embutidas, moldura do tema)."""
import base64, html, json, os, re, sys

K = 'luva-de-boxe-muay-thai-gingpai'
LINK_FEM = '/produtos/luva-de-boxe-feminina-gingpai/'
SRC = '/mnt/user-data/uploads/GINGPAI/Artes/luva-boxe-muay-thai-gingpai/'
OUT = '/mnt/user-data/outputs/gingpai-luva/'
os.makedirs(OUT, exist_ok=True)

INK = '#01010c'; MUT = '#45454f'; BLUE = '#0c0cf4'; LINE = '#e2e2e8'; WHITE = '#f4f4f4'
LG = "'League Gothic',Impact,'Arial Narrow',sans-serif"
BODY = 'clamp(19px,1.8vw,22px)'
H2 = f"font-family:{LG};font-weight:400;text-transform:uppercase;letter-spacing:.4px;line-height:1.03;color:{INK};margin:0 0 10px;font-size:clamp(30px,3.6vw,44px)"
H2BIG = H2.replace("clamp(30px,3.6vw,44px)", "clamp(38px,5.2vw,64px)")
def NUM(n):
    return f'<span style="display:inline-block;font-family:{LG};font-size:clamp(46px,6vw,76px);line-height:.9;color:{BLUE};border-bottom:3px solid {INK};padding:0 2px 6px 0;margin:0 0 12px">{n}</span><br>'
P = f"font-size:{BODY};line-height:1.55;color:{MUT};margin:0"
PSIDE = f"font-size:16px;line-height:1.5;color:{MUT};margin:0"

IMG = {
    'b1': (f'{K}-b1-forro.webp', 'Interior acolchoado da luva de boxe GINGPAI em close', '4/3'),
    'b2': (f'{K}-b2-velcro-loop.webp', 'Selo GINGPAI na tira de velcro que firma o punho da luva', '3/4'),
    'b3': (f'{K}-b3-treino-saco.webp', 'Treino de boxe no saco de pancada com luva GINGPAI branca e dourada', '4/3'),
    'b6': (f'{K}-b6-faixa-treino.webp', 'Luva de boxe GINGPAI preta e dourada no punho durante o treino na academia', '4/3'),
    'b4': (f'{K}-b4-palma-tela.webp', 'Close da tela de ventilação na palma da luva GINGPAI', '3/4'),
    'b5a': (f'{K}-b5-preto-dourado.webp', 'Luva de boxe GINGPAI preta e dourada vista de frente e de lado', '1/1'),
    'b5b': (f'{K}-b5-branco-dourado.webp', 'Luva de boxe GINGPAI branca e dourada vista de frente e de lado', '1/1'),
}

def img(key, src_fn, side=None):
    f, alt, ar = IMG[key]
    cls = 'gp-img gp-mv' + (f' gp-{side}' if side else '')
    return (f'<div class="{cls}" style="border-radius:10px;overflow:hidden;aspect-ratio:{ar};background:#ececf0">'
            f'<img src="{src_fn(f)}" alt="{html.escape(alt)}" loading="lazy" width="900" '
            f'style="width:100%;height:100%;object-fit:cover;display:block"></div>')

FAQ = [
    ('Qual o tamanho de luva de boxe ideal para mim?',
     'Meça a mão do punho à ponta do dedo médio e use a tabela acima. Até 18 cm, 8 oz; de 18 a 20 cm, 10 oz; de 20 a 21 cm, 12 oz; acima de 21 cm, 14 ou 16 oz. Esta luva veste um pouco grande: na dúvida, escolha o peso menor.'),
    ('Luva de boxe serve para Muay Thai?',
     'Sim. A luva de boxe GINGPAI é fechada e acolchoada, e serve para os socos no saco, no aparador e na manopla do Muay Thai, além do treino de Boxe.'),
    ('Qual a diferença entre luva de boxe de 12 oz e de 14 oz?',
     'A de 14 oz tem mais enchimento, é um pouco maior (30 × 18 cm contra 29,5 × 16,5 cm) e serve para mãos a partir de 21 cm. A de 12 oz é mais leve e serve para mãos de 20 a 21 cm.'),
    ('Que luva de boxe usar no sparring?',
     'No sparring, as academias costumam pedir luvas de 14 ou 16 oz, porque o enchimento maior amortece o golpe no parceiro. Confirme com o seu professor o peso que a sua academia usa.'),
    ('Qual luva de boxe comprar para começar a treinar?',
     'Uma luva fechada no peso da sua mão já serve para as primeiras aulas de saco e aparador. Use a tabela de tamanho e, se for fazer sparring, prefira 14 ou 16 oz.'),
    ('Como limpar a luva de boxe?',
     'Depois do treino, deixe a luva aberta e secar à sombra, com o velcro solto. Limpe por fora com pano úmido e sabão neutro. Não coloque na máquina de lavar nem no sol forte. Usar bandagem ajuda a manter o interior limpo.'),
]
GUIA = [('6 oz', '12 a 16 cm', '1,10 a 1,50 m', '22,5 × 13 cm'),
        ('8 oz', '16 a 18 cm', '1,50 a 1,65 m', '26 × 15 cm'),
        ('10 oz', '18 a 20 cm', '1,65 a 1,80 m', '29 × 15,5 cm'),
        ('12 oz', '20 a 21 cm', '1,80 a 1,90 m', '29,5 × 16,5 cm'),
        ('14 oz', '21 a 22 cm', '1,90 a 2,00 m', '30 × 18 cm'),
        ('16 oz', '21 a 23 cm', 'acima de 2,00 m', '30 × 18,5 cm')]
SPEC = [('Tipo', 'Luva de boxe fechada'), ('Material externo', 'Couro PU'), ('Interior', 'Forro em três camadas'),
        ('Fecho', 'Tira de velcro larga no punho'), ('Palma', 'Tela de ventilação'),
        ('Pesos', '6, 8, 10, 12, 14 e 16 oz'),
        ('Cores', 'Preto, preto e vermelho, preto e dourado, branco e dourado, preto e branco e branco e preto'),
        ('Na caixa', '1 par')]

SCRIPT = r"""<script>
(function(){
var R=document.getElementById('gp-landing');if(!R||R.dataset.gpOn)return;R.dataset.gpOn='1';
if(!document.querySelector('link[href*="League+Gothic"]')){var l=document.createElement('link');l.rel='stylesheet';l.href='https://fonts.googleapis.com/css2?family=League+Gothic&display=swap';document.head.appendChild(l);}
var red=window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches;
var s=document.createElement('style');s.textContent=
'@media (min-width:760px){#gp-landing .gp-wide>.gp-img{flex:0 0 58%!important;margin:0!important;border-radius:10px!important}#gp-landing .gp-band{margin:0 0 48px!important}#gp-landing .gp-band{aspect-ratio:21/9!important}#gp-landing .gp-band img{object-position:50% 92%!important}#gp-landing .gp-band-tx{justify-content:center!important;width:62%;box-sizing:border-box;padding:44px!important;background:linear-gradient(90deg,rgba(1,1,12,.9) 0%,rgba(1,1,12,.6) 60%,rgba(1,1,12,0) 100%)!important}#gp-landing .gp-side>.gp-img{flex:0 0 48%!important;aspect-ratio:4/3.4!important}#gp-landing .gp-side{gap:44px!important;margin-bottom:48px!important}#gp-landing .gp-side p{font-size:clamp(19px,1.8vw,22px)!important}#gp-landing .gp-wide{margin-bottom:48px!important}#gp-landing .gp-band{border-radius:12px;margin-left:0!important;margin-right:0!important}#gp-landing .gp-duo{max-width:760px}}'+
(red?'':'#gp-landing .gp-mv{opacity:0;transform:translateY(22px);transition:opacity .7s ease,transform .7s cubic-bezier(.2,.7,.2,1)}#gp-landing .gp-mv.gp-l{transform:translateX(-36px)}#gp-landing .gp-mv.gp-r{transform:translateX(36px)}#gp-landing .gp-mv.gp-in{opacity:1;transform:none}#gp-landing .gp-img img{transform:scale(1.1);transition:transform 1.4s cubic-bezier(.2,.7,.2,1)}#gp-landing .gp-img.gp-in img{transform:scale(1)}#gp-landing .gp-img:hover img{transform:scale(1.04)}#gp-landing .gp-hl .gp-mv:nth-child(2){transition-delay:.1s}#gp-landing .gp-hl .gp-mv:nth-child(3){transition-delay:.2s}#gp-landing .gp-bar{transform:scaleY(0);transform-origin:top;transition:transform .6s .3s ease}#gp-landing .gp-guide.gp-in .gp-bar{transform:scaleY(1)}')+
'#gp-landing summary::-webkit-details-marker{display:none}#gp-landing summary .gp-plus{transition:transform .25s}#gp-landing details[open] summary .gp-plus{transform:rotate(45deg)}'+
'#gp-fixo{position:fixed;left:0;right:0;bottom:0;display:flex;justify-content:center;padding:10px 16px;padding-bottom:calc(10px + env(safe-area-inset-bottom));background:#fff;border-top:1px solid #e2e2e8;box-shadow:0 -4px 16px rgba(1,1,12,.08);z-index:9990;transition:opacity .3s,transform .3s}#gp-fixo.gp-off{opacity:0;transform:translateY(100%);pointer-events:none}#gp-fixo a{width:100%;max-width:560px;height:52px;display:flex;align-items:center;justify-content:center;background:#0c0cf4;color:#f4f4f4;text-decoration:none;font-family:"League Gothic",Impact,sans-serif;font-size:25px;letter-spacing:1px;text-transform:uppercase;border-radius:6px}';
document.head.appendChild(s);
var els=R.querySelectorAll('.gp-mv,.gp-guide');
if(red||!('IntersectionObserver' in window)){for(var i=0;i<els.length;i++)els[i].classList.add('gp-in');}
else{var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('gp-in');io.unobserve(e.target);}});},{threshold:.15});for(var j=0;j<els.length;j++)io.observe(els[j]);}
var rw=R.querySelector('.gp-rows'),oz=R.querySelectorAll('.gp-oz');
if(rw&&oz.length===6){var LB=['12 a 16 cm','16 a 18 cm','18 a 20 cm','20 a 21 cm','21 a 22 cm','22 a 23 cm'],OZ=['6 oz','8 oz','10 oz','12 oz','14 oz','16 oz'],LV=['22,5 × 13 cm','26 × 15 cm','29 × 15,5 cm','29,5 × 16,5 cm','30 × 18 cm','30 × 18,5 cm'];
var bx=document.createElement('div');bx.style.cssText='margin:0 0 16px';
var h='<p style="font-size:15px;font-weight:600;letter-spacing:.4px;text-transform:uppercase;color:#01010c;margin:0 0 10px">Qual o comprimento da sua mão?</p><div style="display:flex;flex-wrap:wrap;gap:8px">';
for(var c=0;c<6;c++)h+='<span class="gp-chip" role="button" tabindex="0" style="display:inline-flex;align-items:center;min-height:44px;padding:0 14px;border:2px solid #01010c;border-radius:6px;font-size:15px;font-weight:600;color:#01010c;background:#fff;cursor:pointer;user-select:none">'+LB[c]+'</span>';
h+='</div><p class="gp-res" aria-live="polite" style="font-size:17px;line-height:1.45;color:#45454f;margin:12px 0 0;min-height:52px">Toque em uma medida para ver o seu peso.</p>';
bx.innerHTML=h;rw.parentNode.insertBefore(bx,rw);
var ch=bx.querySelectorAll('.gp-chip'),rs=bx.querySelector('.gp-res');
var pick=function(k){for(var q=0;q<6;q++){var on=q===k;ch[q].style.background=on?'#0c0cf4':'#fff';ch[q].style.color=on?'#f4f4f4':'#01010c';ch[q].style.borderColor=on?'#0c0cf4':'#01010c';ch[q].setAttribute('aria-pressed',on?'true':'false');oz[q].style.background=on?'#ececfe':'transparent';oz[q].style.boxShadow=on?'inset 5px 0 0 #0c0cf4':'none';}
rs.innerHTML='<span style="color:#45454f">Seu peso: </span><b style="font-family:\'League Gothic\',Impact,sans-serif;font-weight:400;font-size:40px;line-height:1;color:#0c0cf4;text-transform:uppercase;vertical-align:-4px">'+OZ[k]+'</b><span style="color:#45454f"> · luva de '+LV[k]+'</span>';};
for(var z=0;z<6;z++)(function(k){ch[k].addEventListener('click',function(){pick(k);});ch[k].addEventListener('keydown',function(e){if(e.key==='Enter'||e.key===' '){e.preventDefault();pick(k);}});})(z);}
var form=document.querySelector('form.js-product-form')||document.querySelector('.js-product-form');
var real=document.querySelector('.js-addtocart')||(form&&form.querySelector('[type=submit]'));
if(document.querySelector('.js-product-buy-container-fixed,.product-buy-container-fixed'))return;
var w=document.createElement('div');w.id='gp-fixo';w.className='gp-off';w.innerHTML='<a href="#" role="button">Adicionar ao carrinho</a>';document.body.appendChild(w);
var a=w.firstChild,inDesc=false,realVis=false;
function upd(){w.classList.toggle('gp-off',!inDesc||realVis);}
if('IntersectionObserver' in window){new IntersectionObserver(function(es){inDesc=es[0].isIntersecting;upd();}).observe(R);if(real)new IntersectionObserver(function(es){realVis=es[0].isIntersecting;upd();}).observe(real);}
a.addEventListener('click',function(e){e.preventDefault();if(a.dataset.b)return;var bt=document.querySelector('.js-addtocart')||(form&&form.querySelector('[type=submit]'));if(!bt&&!form)return;a.dataset.b='1';a.textContent='Adicionando ao carrinho';if(bt)bt.click();else form.submit();setTimeout(function(){a.textContent='Adicionar ao carrinho';a.dataset.b='';},2500);});
})();
</script>"""


def build(src_fn):
    o = []
    o.append(f'<div id="gp-landing" style="font-family:Inter,system-ui,-apple-system,sans-serif;color:{INK};max-width:980px;margin:0 auto;padding:8px 18px 24px;overflow-x:clip">')
    o.append('<link href="https://fonts.googleapis.com/css2?family=League+Gothic&display=swap" rel="stylesheet">')
    # abertura
    o.append(f'<p class="gp-mv" style="font-size:{BODY};line-height:1.55;color:{INK};margin:0 0 18px;max-width:62ch">'
             f'A <strong style="font-weight:600;color:{INK}">luva de boxe GINGPAI</strong> é a mesma luva fechada em seis pesos, do 6 ao 16 oz, para treinar saco, aparador e sparring no Boxe e no Muay Thai. Por fora é couro PU, por dentro tem forro em três camadas, e o velcro largo firma o punho. A tabela abaixo mostra qual peso escolher pelo tamanho da mão.</p>')
    hl = [('6 pesos', 'do 6 ao 16 oz'), ('3 camadas', 'de forro por dentro'), ('6 cores', 'do preto ao branco')]
    o.append('<div class="gp-hl" style="display:flex;gap:8px;margin:0 0 30px;max-width:560px">' + ''.join(
        f'<div class="gp-mv" style="flex:1 1 0;min-width:0;border:1px solid {LINE};border-radius:10px;padding:12px 4px;text-align:center;font-size:15px;line-height:1.3;color:{MUT}">'
        f'<b style="display:block;font-family:{LG};font-weight:400;font-size:clamp(26px,3vw,30px);line-height:1;color:{BLUE};text-transform:uppercase;margin:0 0 4px">{a}</b>{b}</div>'
        for a, b in hl) + '</div>')

    # bloco grande: imagem e texto como irmãos diretos
    def wide2(key, title, text, rev=False, n=''):
        d = 'row-reverse' if rev else 'row'
        im = img(key, src_fn).replace('style="border-radius:10px', 'style="flex:0 0 calc(100% + 36px);margin:0 -18px;border-radius:0', 1)
        return (f'<div class="gp-wide" style="display:flex;flex-wrap:wrap;flex-direction:{d};gap:14px 44px;align-items:center;margin:0 0 32px">'
                f'{im}<div class="gp-mv" style="flex:1 1 260px">{NUM(n)}<h2 style="{H2BIG}">{title}</h2><p style="{P}">{text}</p></div></div>')

    def side(key, title, text, rev=False, live=False, n=''):
        d = 'row-reverse' if rev else 'row'
        im = img(key, src_fn, 'r' if rev else 'l').replace('style="border-radius', 'style="flex:0 0 44%;position:relative;border-radius', 1)
        return (f'<div class="gp-side" style="display:flex;flex-direction:{d};gap:14px;align-items:center;margin:0 0 30px">'
                f'{im}<div class="gp-mv gp-{"l" if rev else "r"}" style="flex:1 1 0;min-width:0">{NUM(n)}<h2 style="{H2};font-size:clamp(28px,4.4vw,56px)">{title}</h2><p style="{PSIDE}">{text}</p></div></div>')

    o.append(wide2('b1', 'Três camadas contra o impacto',
                   'O forro interno em três camadas amortece cada soco no saco e no aparador. Você treina round após round com a mão firme dentro da luva.', n='01'))
    o.append(side('b2', 'Punho firme no velcro', 'A tira larga dá a volta no punho e segura a luva no lugar.', n='02'))
    o.append(wide2('b3', 'Do saco ao sparring',
                   'É uma luva de boxe para treino do dia a dia. Serve para saco de pancada, aparador e manopla, e nos pesos maiores para o sparring, no Boxe e no Muay Thai.', rev=True, n='03'))
    # faixa: foto de treino com a frase por cima (texto em HTML, não na imagem)
    o.append(f'<div class="gp-band gp-mv" style="position:relative;overflow:hidden;background:{INK};margin:4px -18px 34px;display:flex;flex-direction:column;aspect-ratio:4/5;container-type:inline-size">'
             f'<img src="{src_fn(IMG["b6"][0])}" alt="{html.escape(IMG["b6"][1])}" loading="lazy" width="1485" style="position:absolute;left:0;top:0;width:100%;height:100%;display:block;object-fit:cover;object-position:82% 50%">'
             f'<div class="gp-band-tx" style="position:relative;flex:1 1 auto;display:flex;flex-direction:column;justify-content:flex-start;padding:26px 18px;background:linear-gradient(180deg,rgba(1,1,12,.86) 0%,rgba(1,1,12,.55) 34%,rgba(1,1,12,0) 58%)">'
             f'<p style="font-family:{LG};text-transform:uppercase;font-size:clamp(40px,5vw,60px);font-size:clamp(44px,6.6cqw,84px);line-height:.98;letter-spacing:.4px;color:{WHITE};margin:0">Equipamento certo,<br>treino de verdade.</p>'
             f'<p style="font-size:16px;line-height:1.5;color:{WHITE};margin:12px 0 0;max-width:34ch">Boxe e Muay Thai para quem está começando, para quem já treina e para quem está evoluindo.</p></div></div>')
    o.append(side('b4', 'Palma com tela', 'A tela na palma deixa o ar circular durante o treino e mantém a pegada.', rev=True, n='04'))
    # dupla
    def fig(key, cap):
        return (f'<figure style="margin:0;flex:1 1 0">{img(key, src_fn)}'
                f'<figcaption style="font-size:15px;font-weight:500;color:{INK};margin-top:8px">{cap}</figcaption></figure>')
    o.append(f'<div class="gp-mv" style="margin:0 0 34px"><h2 style="{H2}">Seis cores, seis pesos</h2>'
             f'<p style="{P}">Do preto total ao branco e dourado, para quem procura uma luva de boxe masculina ou prefere cores fortes. Todas saem nos seis pesos.</p>'
             f'<div class="gp-duo" style="display:flex;gap:12px;margin-top:14px">{fig("b5a", "Preto e dourado")}{fig("b5b", "Branco e dourado")}</div></div>')
    # guia
    lab = f"font-size:13px;font-weight:600;letter-spacing:.4px;text-transform:uppercase;color:#5a5a66"
    val = f"font-size:16px;color:{INK}"
    rows = ''.join(
        f'<div class="gp-oz" style="display:flex;align-items:center;gap:14px;padding:11px 8px;border-bottom:1px solid {LINE};transition:background .25s">'
        f'<div style="flex:0 0 78px;font-family:{LG};font-size:34px;line-height:1;color:{BLUE}">{a.upper()}</div>'
        f'<div style="flex:1 1 0;min-width:0;display:flex;flex-wrap:wrap;gap:2px 18px">'
        f'<span style="{val};flex:1 1 150px"><span style="{lab}">Mão </span>{b}</span>'
        f'<span style="{val};flex:1 1 150px"><span style="{lab}">Altura </span>{c}</span>'
        f'<span style="{val};flex:1 1 150px"><span style="{lab}">Luva </span>{d}</span></div></div>' for a, b, c, d in GUIA)
    o.append(f'<div class="gp-guide" style="position:relative;border:2px solid {INK};border-left:7px solid {BLUE};border-radius:12px;padding:18px 16px 16px 18px;margin:0 0 34px;max-width:760px">'
             f'<h2 style="{H2};font-size:clamp(28px,3.4vw,40px)">Tamanho da luva de boxe: como escolher</h2>'
             f'<p style="{P};margin:0 0 14px">O tamanho da luva de boxe é medido em onças (oz). Escolha pelo tamanho da mão e pelo tipo de treino. Esta luva veste um pouco grande: se ficar entre dois pesos, fique com o menor.</p>'
             f'<div class="gp-rows" style="border-top:2px solid {INK}">{rows}</div>'
             f'<p style="font-size:17px;line-height:1.5;color:{MUT};margin:14px 0 0">Pelo tipo de treino: luvas mais leves deixam o soco mais rápido no saco e no aparador. Luvas mais pesadas têm mais enchimento e são as mais usadas no sparring, como 14 e 16 oz.</p>'
             f'<p style="font-size:17px;line-height:1.5;font-weight:600;color:{BLUE};margin:10px 0 0">Esta luva cobre todos os pesos da tabela.</p>'
             f'<p style="font-size:14px;line-height:1.5;color:#5a5a66;margin:8px 0 0">"Mão" é o comprimento do punho à ponta do dedo médio. Cada academia tem a sua regra para sparring: confirme com o seu professor.</p></div>')
    # especificações
    o.append(f'<h2 style="{H2};font-size:clamp(28px,3.4vw,40px)">Especificações</h2>'
             f'<table style="width:100%;border-collapse:collapse;margin:0 0 30px;max-width:760px">' + ''.join(
                 f'<tr><td style="padding:10px 12px 10px 0;border-bottom:1px solid {LINE};font-size:17px;color:#5a5a66;width:38%;vertical-align:top">{a}</td>'
                 f'<td style="padding:10px 0;border-bottom:1px solid {LINE};font-size:17px;color:{INK}">{b}</td></tr>' for a, b in SPEC) + '</table>')
    # FAQ
    o.append(f'<h2 style="{H2};font-size:clamp(28px,3.4vw,40px)">Dúvidas frequentes</h2><div style="max-width:760px;margin:0 0 20px">' + ''.join(
        f'<details style="border-bottom:1px solid {LINE};padding:14px 0">'
        f'<summary style="font-weight:600;font-size:clamp(18px,1.7vw,22px);line-height:1.4;color:{INK};cursor:pointer;list-style:none;display:flex;justify-content:space-between;gap:12px">'
        f'<span style="color:{INK}">{q}</span><span class="gp-plus" style="color:{BLUE};font-size:24px;line-height:1">+</span></summary>'
        f'<p style="font-size:clamp(18px,1.7vw,21px);line-height:1.55;color:{MUT};margin:10px 0 0">{a}</p></details>' for q, a in FAQ) + '</div>')
    o.append(SCRIPT)
    o.append('</div>')
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ]}
    o.append('<script type="application/ld+json">' + json.dumps(ld, ensure_ascii=False) + '</script>')
    return '\n'.join(o)


def b64(f):
    p = SRC + 'landing/final/' + f
    if not os.path.exists(p): p = '/home/claude/gp/extra/' + f
    return 'data:image/webp;base64,' + base64.b64encode(open(p, 'rb').read()).decode()

rascunho = build(lambda f: f'URL-DA-IMAGEM/{f}')
open(OUT + f'{K}-codigo-nuvemshop-RASCUNHO-v3.html', 'w').write(rascunho)
desc_prev = build(b64)
capa = 'data:image/webp;base64,' + base64.b64encode(open(SRC + 'galeria/' + f'{K}-01-capa.webp', 'rb').read()).decode()

FONT = base64.b64encode(open('/mnt/user-data/uploads/GINGPAI/Artes/_fontes/LeagueGothic.ttf','rb').read()).decode()
shell = f"""<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&display=swap" rel="stylesheet">
<style>@font-face{{font-family:"League Gothic";src:url(data:font/ttf;base64,{FONT}) format("truetype")}}body{{margin:0;background:#fff;font-family:Inter,system-ui,sans-serif}}.t{{background:#f3f3f6;color:#8a8a96;font-size:12px;text-align:center}}
.top{{display:flex;flex-wrap:wrap}}.top>div{{flex:1 1 320px}}</style></head><body>
<div class="t" style="height:52px;display:flex;align-items:center;justify-content:center">Cabeçalho da loja (tema)</div>
<div class="top"><div style="background:#fff"><img src="{capa}" alt="" style="width:100%;display:block;max-width:520px;margin:0 auto"></div>
<div class="t" style="padding:18px;text-align:left"><div style="font-size:21px;color:#01010c;font-weight:600;line-height:1.25">Luva de Boxe e Muay Thai GINGPAI 6 a 16 oz</div>
<div style="font-size:12px">Nome do produto (H1 do tema)</div><div style="font-size:22px;color:#01010c;margin:8px 0">R$ —</div>
<form class="js-product-form" onsubmit="return false"><select style="font-size:16px;padding:8px;margin:0 0 10px;width:100%"><option>Peso: 12 oz</option></select>
<button class="js-addtocart" style="width:100%;background:#0c0cf4;color:#fff;border:0;border-radius:8px;padding:13px;font-size:16px">Comprar</button></form></div></div>
<div style="padding-top:18px">{desc_prev}</div>
<div class="t" style="height:300px;display:flex;align-items:center;justify-content:center">Avaliações, relacionados e rodapé (tema)</div>
</body></html>"""
open(OUT + '_shell_v3.html', 'w').write(shell)
srcdoc = html.escape(shell, quote=True)
prev = f"""<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Prévia — Luva de Boxe e Muay Thai GINGPAI</title>
<style>body{{margin:0;background:#e9e9ee;font-family:system-ui,sans-serif}}.bar{{display:flex;gap:10px;justify-content:center;padding:14px;flex-wrap:wrap}}
button{{font:500 14px system-ui;padding:10px 18px;border-radius:999px;border:1px solid #c9c9d2;background:#fff;color:#01010c;cursor:pointer;min-height:44px}}
button[aria-pressed=true]{{background:#01010c;color:#fff}}iframe{{display:block;margin:0 auto 40px;border:10px solid #01010c;border-radius:30px;background:#fff;height:85vh;width:390px;max-width:100%;transition:width .3s}}
iframe.d{{width:1100px;border-radius:12px;border-width:6px}}p{{text-align:center;color:#5a5a66;font-size:13px;margin:0 0 10px}}</style></head><body>
<div class="bar"><button id="m" aria-pressed="true">Celular</button><button id="d" aria-pressed="false">Computador</button></div>
<p>Prévia da descrição · cinza = tema da Nuvemshop · a frase da faixa azul ainda não foi aprovada</p>
<iframe id="f" title="Prévia da página" srcdoc="{srcdoc}"></iframe>
<script>var f=document.getElementById('f'),m=document.getElementById('m'),d=document.getElementById('d');
m.onclick=function(){{f.classList.remove('d');m.setAttribute('aria-pressed','true');d.setAttribute('aria-pressed','false')}};
d.onclick=function(){{f.classList.add('d');d.setAttribute('aria-pressed','true');m.setAttribute('aria-pressed','false')}};</script></body></html>"""
open(OUT + f'previa-{K}-v3.html', 'w').write(prev)
print('ok', len(rascunho), len(prev))


final = build(lambda f: 'https://cdn.jsdelivr.net/gh/JotaJunior10/gingpai-imagens@f9a54542802bc8efb6c400365cf5ac5c8a1a8301/luva-boxe-muay-thai/descricao/' + f)
open(OUT + f'{K}-codigo-nuvemshop-FINAL-v3.html', 'w').write(final)
