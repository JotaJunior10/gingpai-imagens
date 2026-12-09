import subprocess, numpy as np, sys
from PIL import Image, ImageDraw
A=Image.open('ger/cenaA_fix.png').convert('RGB'); B=Image.open('ger/cenaB_fix.png').convert('RGB'); P=Image.open('ger/faixaPC.png').convert('RGB')
FPS=25; XF=20  # quadros de fusão
def ease(t): return t*t*(3-2*t)
def clampbox(img,b):
    W0,H0=img.size; bw=min(b[2]-b[0],W0); bh=min(b[3]-b[1],H0); r=(b[2]-b[0])/(b[3]-b[1])
    if r > bw/bh: bh=bw/r
    else: bw=bh*r
    cx=min(max((b[0]+b[2])/2,bw/2),W0-bw/2); cy=min(max((b[1]+b[3])/2,bh/2),H0-bh/2)
    return (max(0.0,cx-bw/2),max(0.0,cy-bh/2),min(float(W0),cx+bw/2),min(float(H0),cy+bh/2))
class shot:
    def __init__(s,img,box0,box1,n,size): s.img,s.b0,s.b1,s.n,s.size=img,box0,box1,n,size
    def __len__(s): return s.n
    def __getitem__(s,i):
        t=ease(i/(s.n-1)); b=[s.b0[k]+(s.b1[k]-s.b0[k])*t for k in range(4)]
        return np.asarray(s.img.resize(s.size, Image.BICUBIC, box=clampbox(s.img,b)), dtype=np.float32)
def seq(shots):
    n=len(shots)
    for q in range(n):
        cur=shots[q]; nxt=shots[(q+1)%n]
        for i in range(XF,len(cur)-XF): yield cur[i]
        for k in range(XF):
            a=ease((k+1)/(XF+1)); yield cur[len(cur)-XF+k]*(1-a)+nxt[k]*a
def enc(frames, size, path, post=None):
    p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{size[0]}x{size[1]}','-r',str(FPS),'-i','-','-an','-c:v','libx264','-preset','slow','-crf','27','-pix_fmt','yuv420p','-movflags','+faststart',path],stdin=subprocess.PIPE)
    for f in frames:
        if post is not None: f=post(f)
        p.stdin.write(np.clip(f,0,255).astype(np.uint8).tobytes())
    p.stdin.close(); p.wait()
# ---- computador 21:9 (1920x816); assunto à direita, esquerda calma para a frase
S=(1600,680); r=S[0]/S[1]
def box(cx,cy,w): h=w/r; return (cx-w/2,cy-h/2,cx+w/2,cy+h/2)
pc=[shot(P, box(1584,672,3168), box(1700,660,2900), 95, S),
    shot(A, box(1614,760,1828), box(1680,740,1640), 90, S),
    shot(P, box(2050,640,2200), box(2180,700,1950), 90, S)]
enc(seq(pc), S, 'vid/luva-de-boxe-muay-thai-gingpai-faixa-pc.mp4')
# ---- celular 2:3 (720x1080): área escura em cima, planos embaixo
W,H=720,1080; ph=(720,668); top=H-ph[1]; rr=ph[0]/ph[1]
def vb(cx,cy,w): h=w/rr; return (cx-w/2,cy-h/2,cx+w/2,cy+h/2)
cel=[shot(P, vb(2365,672,1449), vb(2400,690,1330), 95, ph),
     shot(A, vb(1640,780,1500), vb(1690,760,1340), 90, ph),
     shot(B, vb(920,880,1500), vb(900,900,1340), 90, ph)]
INK=np.array([1,1,12],np.float32); bgc=np.array([24,29,40],np.float32)
ys=np.arange(H,dtype=np.float32)[:,None,None]
bgm=np.clip((ys-top*0.25)/(top*0.9),0,1); BG=INK*(1-bgm)+bgc*bgm; BG=np.repeat(BG,W,axis=1)
al=np.clip((np.arange(ph[1],dtype=np.float32)/150),0,1)**1.6; al=al[:,None,None]
def comp(f):
    c=BG.copy(); c[top:]=c[top:]*(1-al)+f*al; return c
enc(seq(cel), (W,H), 'vid/luva-de-boxe-muay-thai-gingpai-faixa-cel.mp4', post=comp)
