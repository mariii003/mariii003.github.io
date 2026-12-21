from PIL import Image, ImageFilter, ImageOps
import numpy as np, json
I='/tmp/site/img/'
W,H=1200,900
def tile(bg,logo,maxw=0.62,maxh=0.42):
    t=Image.new('RGB',(W,H),bg)
    lw,lh=logo.size; s=min(W*maxw/lw,H*maxh/lh)
    logo=logo.resize((int(lw*s),int(lh*s)),Image.LANCZOS)
    pos=((W-logo.width)//2,(H-logo.height)//2)
    if logo.mode=='RGBA': t.paste(logo,pos,logo)
    else: t.paste(logo,pos)
    return t
def from_white(img,thr=235):
    """make near-white transparent (soft)"""
    a=np.array(img.convert('RGB')).astype(int)
    d=255-a.min(axis=2)
    alpha=np.clip((d-8)*255/(255-thr-8+1e-6)*0.2+0,0,255)
    alpha=np.clip((d-6)*255/max(1,np.percentile(d,99.5)-6),0,255).astype('uint8')
    rgba=np.dstack([a.astype('uint8'),alpha]);return Image.fromarray(rgba,'RGBA')
def recolor(img_rgba,col):
    a=np.array(img_rgba);a[...,:3]=col;return Image.fromarray(a,'RGBA')
out={}
# Kokon: plain purple wordmark on white -> cream on purple
k=Image.open(I+'kokon/logo.jpg').convert('RGB').crop((60,190,480,310))
kp=np.array(k).astype(int); kc=tuple(int(v) for v in np.median(kp[kp.sum(2)<300],axis=0))
ka=from_white(k);
t=tile(kc,recolor(ka,(251,244,228)),0.6,0.3); t.save(I+'logos/t_kokon.jpg',quality=90); out['kokon']=kc
# Efir: black on white -> white on black
e=Image.open(I+'efir/logo.jpg').convert('RGB')
ea=from_white(e); t=tile((14,14,14),recolor(ea,(245,242,236)),0.72,0.34); t.save(I+'logos/t_efir.jpg',quality=90)
# MoiMarshruty: mask coral + pin from banner
m=np.array(Image.open(I+'mm/banner.jpg').convert('RGB').crop((300,40,1300,190))).astype(int)
r,g,b=m[...,0],m[...,1],m[...,2]
coral=(r>200)&(g>90)&(g<180)&(b<150)&(r-b>90)
pinb=np.zeros_like(coral);pink=np.zeros_like(coral);x0,x1=130,215
sub=m[:,x0:x1];sr,sg,sb=sub[...,0],sub[...,1],sub[...,2]
pinb[:,x0:x1]=(sb>180)&(sr<150);pink[:,x0:x1]=(sr+sg+sb)<150
cc=np.median(m[coral],axis=0).astype(int);bc=np.median(m[pinb],axis=0).astype(int)
rgb=np.full(m.shape,255,dtype=np.uint8);alpha=np.zeros(m.shape[:2],dtype=np.uint8)
for msk,col in ((coral,cc),(pinb,bc),(pink,(20,20,20))):
    rgb[msk]=col;alpha[msk]=255
A=Image.fromarray(alpha).resize((alpha.shape[1]*3,alpha.shape[0]*3),Image.BICUBIC).filter(ImageFilter.GaussianBlur(1.6)).point(lambda v:0 if v<100 else (255 if v>155 else (v-100)*255//55))
RGB=Image.fromarray(rgb).resize(A.size,Image.NEAREST)
mm=RGB.convert('RGBA');mm.putalpha(A)
t=tile((255,247,242),mm,0.74,0.3); t.save(I+'logos/t_mm.jpg',quality=90); out['mm']=(tuple(cc),tuple(bc))
# Flowers and Balance: on white
f=Image.open(I+'logos/flowers.jpg').convert('RGB'); fb=tuple(int(v) for v in np.median(np.array(f)[:6].reshape(-1,3),axis=0)); t=tile(fb,f,0.8,0.62); t.save(I+'logos/t_flowers.jpg',quality=90)
bl=Image.open(I+'logos/balance.jpg').convert('RGB'); t=tile((255,255,255),bl,0.72,0.3); t.save(I+'logos/t_balance.jpg',quality=90)
# interim card: 2x2
c=Image.new('RGB',(1360,1020),(244,241,236));g=16;cw,ch=(1360-3*g)//2,(1020-3*g)//2
for i,n in enumerate(['kokon','efir','mm','flowers']):
    tt=Image.open(I+f'logos/t_{n}.jpg').resize((cw,ch),Image.LANCZOS)
    c.paste(tt,(g+(i%2)*(cw+g),g+(i//2)*(ch+g)))
c.save(I+'logos/card_grid.jpg',quality=88)
s=json.load(open('/tmp/build/sizes.json'))
for n in ['kokon','efir','mm','flowers','balance']: s[f'logos/t_{n}.jpg']=[W,H]
s['logos/card_grid.jpg']=[1360,1020]
json.dump(s,open('/tmp/build/sizes.json','w'))
print(out)
