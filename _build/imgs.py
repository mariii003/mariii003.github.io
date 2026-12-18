import subprocess, os, json
from PIL import Image
P='/mnt/project-files/'; A=P+'portfolio/assets/'; E='/tmp/ex/'
def e(n): return E+n
M={
'me/hero.jpg':e('img-001-000.jpg'),'me/night.jpg':e('img-001-001.jpg'),'me/about.jpg':e('img-002-002.jpg'),'me/contact.jpg':e('img-030-133.jpg'),
'krug/cover.jpg':P+'Обложка проекта.jpg','krug/cover2.jpg':P+'обложка 2.jpg','krug/cover3.jpg':P+'обложка 3.jpg','krug/cover4.jpg':P+'обложка.jpg',
'krug/book.jpg':A+'krug/k2_book.jpg','krug/sec.jpg':P+'Обложка проекта 2.jpg',
'books/akh.jpg':e('img-008-011.jpg'),'books/goro.jpg':e('img-008-013.jpg'),'books/tit.jpg':e('img-008-015.jpg'),'books/itten.jpg':e('img-008-017.jpg'),'books/luna.jpg':e('img-008-019.jpg'),
'kokon/cover.jpg':e('img-011-044.jpg'),'kokon/pillow.jpg':e('img-012-045.jpg'),'kokon/n1.jpg':e('img-013-046.jpg'),'kokon/n2.jpg':e('img-013-047.jpg'),'kokon/n3.jpg':e('img-013-048.jpg'),'kokon/n4.jpg':e('img-013-049.jpg'),
'kokon/m1.jpg':A+'kokon/m1.jpg','kokon/m3.jpg':A+'kokon/m3.jpg','kokon/m5.jpg':A+'kokon/m5.jpg','kokon/m7.jpg':A+'kokon/m7.jpg','kokon/logo.jpg':P+'Frame 44.jpg','kokon/assoc.jpg':P+'Frame 45.jpg','kokon/photo.jpg':P+'Frame 42.jpg',
'logos/mantra.jpg':e('img-014-050.jpg'),'logos/mantra_bags.jpg':e('img-014-051.jpg'),'logos/flowers.jpg':e('img-014-052.jpg'),'logos/flowers_card.jpg':e('img-014-053.jpg'),'logos/flowers_sign.jpg':e('img-014-054.jpg'),'logos/balance.jpg':e('img-014-055.jpg'),'logos/balance_cover.jpg':e('img-014-056.jpg'),
'efir/win.jpg':A+'efir/win2.png','efir/win1.jpg':A+'efir/win1.png','efir/abc.jpg':A+'efir/abc.png','efir/muz.jpg':A+'efir/muz.png','efir/logo.jpg':A+'efir/logo.png','efir/vin1.jpg':A+'efir/vin1.png','efir/vin2.jpg':A+'efir/vin2.png','efir/cds.jpg':A+'efir/cds.png','efir/flyer.jpg':A+'efir/flyer.png','efir/card.jpg':A+'efir/card.png','efir/afisha.jpg':A+'efir/afisha.png','efir/tees.jpg':A+'efir/tees_new.png','efir/bag.jpg':A+'efir/bag.png','efir/bottles.jpg':A+'efir/bottles.png',
'efir/pr2.jpg':A+'efir/pr-2.png','efir/pr3.jpg':A+'efir/pr-3.png','efir/pr5.jpg':A+'efir/pr-5.png','efir/pr7.jpg':A+'efir/pr-7.png',
'efir/tb1.jpg':e('img-017-063.jpg'),'efir/tb2.jpg':e('img-017-064.jpg'),'efir/tb3.jpg':e('img-017-065.jpg'),
'posters/rest.jpg':e('img-018-068.jpg'),'posters/rest1.jpg':e('img-018-069.jpg'),'posters/rest2.jpg':e('img-018-070.jpg'),
'posters/gw.jpg':e('img-020-079.jpg'),'posters/gw1.jpg':e('img-020-080.jpg'),'posters/gw2.jpg':e('img-020-081.jpg'),'posters/gw3.jpg':e('img-020-082.jpg'),
'fest/hero.jpg':e('img-021-083.jpg'),'fest/max.jpg':e('img-021-084.jpg'),'fest/zhu.jpg':e('img-021-085.jpg'),'fest/maya.jpg':e('img-021-086.jpg'),'fest/z1.jpg':e('img-022-087.jpg'),'fest/z2.jpg':e('img-022-088.jpg'),'fest/z3.jpg':e('img-022-089.jpg'),'fest/money.jpg':e('img-022-090.jpg'),'fest/tix.jpg':e('img-022-091.jpg'),
'fest/tab.jpg':e('img-023-092.jpg'),'fest/lap.jpg':e('img-023-093.jpg'),'fest/cans.jpg':e('img-023-094.jpg'),'fest/badge.jpg':e('img-023-095.jpg'),'fest/tote.jpg':e('img-023-096.jpg'),
'shop/home.jpg':e('img-024-098.jpg'),'shop/list.jpg':e('img-024-100.jpg'),'shop/card.jpg':e('img-024-102.jpg'),'shop/reg.jpg':e('img-024-104.jpg'),'shop/cart.jpg':e('img-024-106.jpg'),'shop/comp.jpg':e('img-024-108.jpg'),'shop/mac.jpg':A+'adopt/x_mac.png',
'mm/poster.jpg':e('img-025-110.jpg'),'mm/comp.jpg':e('img-027-112.jpg'),'mm/flow.jpg':e('img-027-114.jpg'),'mm/quotes.jpg':e('img-027-116.jpg'),'mm/onboard.jpg':e('img-028-118.jpg'),'mm/screens.jpg':e('img-028-120.jpg'),'mm/auth.jpg':e('img-028-122.jpg'),'mm/camera.jpg':e('img-028-124.jpg'),'mm/feats.jpg':e('img-028-126.jpg'),'mm/uikit.jpg':e('img-029-128.jpg'),'mm/type.jpg':e('img-029-130.jpg'),'mm/enjoy.jpg':e('img-029-132.jpg'),'mm/banner.jpg':P+'Frame 62.jpg',
}
for i in range(9): pass
for i in range(1,9): M[f'posters/end{i}.jpg']=A+f'posters/end{i}.jpg'
for n in ['13','15','16','18','20','22','25','28','30','32','35','36','40','41','43','45.1','45','47','40.2','30.1']:
    M[f'krug/s{n}.jpg']=P+f'{n}.jpg'
for i,n in enumerate(['021','023','025','027','029','031']): M[f'album/a{i}.jpg']=e(f'img-009-{n}.jpg')
for i,n in enumerate(['033','035','037','039','041','043']): M[f'album/c{i}.jpg']=e(f'img-010-{n}.jpg')
out='/tmp/site/img/'; R={}
for d,s in M.items():
    os.makedirs(os.path.dirname(out+d),exist_ok=True)
    im=Image.open(s)
    big=2400 if im.size[0]/im.size[1]>1.8 else 1800
    subprocess.run(['convert',s,'-resize',f'{big}x{big}>','-background','#FCFCFA','-alpha','remove','-alpha','off','-quality','82','-sampling-factor','4:2:0','-strip','-interlace','JPEG',out+d],check=True)
    w,h=Image.open(out+d).size; R[d]=[w,h]
json.dump(R,open('/tmp/build/sizes.json','w'))
print(len(R))
