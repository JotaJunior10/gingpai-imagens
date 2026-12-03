from playwright.sync_api import sync_playwright
from PIL import Image
import sys
THEME="img{height:auto!important;max-width:100%!important}"
jobs=[('v4bug','/mnt/user-data/outputs/gingpai-luva/_shell_v4.html',True,(390,)),
      ('pri','/mnt/user-data/outputs/gingpai-luva/_shell_v5.html',True,(390,820,1280)),
      ('pri-sem','/mnt/user-data/outputs/gingpai-luva/_shell_v5.html',False,(390,1280)),
      ('fem','/mnt/user-data/outputs/fem/_shell_v4.html',True,(390,820,1280))]
with sync_playwright() as p:
    b=p.chromium.launch()
    for name,f,theme,ws in jobs:
        for w in ws:
            pg=b.new_page(viewport={'width':w,'height':900}); er=[]; pg.on('pageerror',lambda e:er.append(str(e)))
            pg.goto('file://'+f)
            if theme: pg.add_style_tag(content=THEME)
            pg.wait_for_timeout(1200)
            pg.evaluate("document.querySelectorAll('#gp-landing .gp-mv').forEach(e=>e.classList.add('gp-in'))"); pg.wait_for_timeout(1600)
            out=f'/home/claude/gp/v5-{name}-{w}.png'; pg.screenshot(path=out,full_page=True)
            r=pg.evaluate("""()=>{const R=document.getElementById('gp-landing');const o={sw:document.documentElement.scrollWidth};
            o.gap=[...R.querySelectorAll('.gp-img img,.gp-band img')].map(i=>{const a=i.getBoundingClientRect(),c=i.parentElement.getBoundingClientRect();return Math.round(c.height-a.height)+'/'+Math.round(c.width-a.width)}).join(' ');
            o.band=(()=>{const e=R.querySelector('.gp-band'),t=R.querySelector('.gp-band-tx');return Math.round(e.getBoundingClientRect().height)+'x'+Math.round(e.getBoundingClientRect().width)+' tx'+t.scrollHeight})();
            o.semCor=[...R.querySelectorAll('*')].filter(e=>e.tagName!=='SCRIPT'&&[...e.childNodes].some(n=>n.nodeType==3&&n.textContent.trim())&&!(e.getAttribute('style')||'').includes('color')).length;return o}""")
            print(name,w,r,er); pg.close()
            im=Image.open(out); h=im.height; cols=4 if w<500 else (3 if w<1000 else 2); s=(h+cols-1)//cols
            row=Image.new('RGB',((w+20)*cols,s),'white')
            for i in range(cols): row.paste(im.crop((0,i*s,w,min(h,(i+1)*s))),(i*(w+20),0))
            if row.width>2400: row=row.resize((2400,int(row.height*2400/row.width)))
            row.save(out.replace('.png','-sheet.png'))
    b.close()
