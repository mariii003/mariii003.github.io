import os,sys; sys.path.insert(0,'/tmp/build'); exec(open(os.environ.get('DATA','/tmp/build/data.py')).read())
LINKS={'krug':'https://deziiign.com/project/f3d5e7c409d44d79b035304bf5f376ed','efir':'https://deziiign.com/project/81c414607bcc461cb56836beb6cbcce1','posters':'https://deziiign.com/project/plakaty-d9b31f903bb24729a04cffde51563271','fest':'https://deziiign.com/project/37b85a954dda4e05acffe8ea4670b35c','shop':'https://deziiign.com/project/e8320e4318694efd990b97b2b82bc287','routes':'https://deziiign.com/project/8f5476ba29af4d50b287582c3418d3ec','kokon':'https://deziiign.com/project/d3d91fee8b414fe889e81dc9cfc255b8'}
CAT={'krug':'pub','books':'pub','album':'pub','kokon':'brand','efir':'brand','logos':'brand','posters':'post','fest':'web','shop':'web','routes':'web'}
TAGS={'krug':['Книга','246×240 мм','7БЦ'],'books':['Книги','Учебники','Аппарат книги'],'album':['Фотоальбом','Диплом','210×210 мм'],
 'kokon':['Бренд с нуля','30+ носителей','Исследование'],'efir':['Фирменный стиль','Авторский шрифт','Кампания'],'logos':['Логотипы','5 брендов'],
 'posters':['Плакаты','3 серии','Ручная графика'],'fest':['Лендинг','Адаптив','Мерч'],'shop':['Интернет‑магазин','UX','UI‑кит'],'routes':['iOS‑приложение','UX/UI','Прототип']}
ORDER=['krug','efir','kokon','routes','books','album','fest','shop','posters','logos']
PD={p['slug']:p for p in P}
TT=lambda s: html.unescape(s)

def card(p,i):
    s=p['slug']; big=' wide' if s in('krug','routes') else ''
    tags=''.join(f'<span>{t}</span>' for t in TAGS[s]+[p['year']])
    return (f'<article class="card{big}{" dk" if p["dark"] else ""} rv" data-cat="{CAT[s]}"><a href="#{s}" class=ph aria-label="Открыть кейс {TT(p["title"])}">{im(p["card"],TT(p["title"]))}<span class=hov>Смотреть кейс</span></a>'
      f'<div class=cbody><div class=ctop><span class=num>{i+1:02d}</span><div class=chips>{tags}</div></div><h3>{p["title"]}</h3><p>{p["lead"]}</p>'
      f'<a class="btn ghost" href="#{s}">Смотреть кейс <i>→</i></a></div></article>')

cards=''.join(card(PD[s],i) for i,s in enumerate(ORDER))
services=['Вёрстка книг','Журналы','Обложки','Фирменный стиль','Логотипы','Авторские шрифты','Плакаты','Лендинги','Интернет‑магазины','Мобильные приложения','Презентации','Упаковка']
mq=''.join(f'<span>{s}</span><b>✦</b>' for s in services)

PRICE={
'Бренд и айдентика':[('Логотип','3 концепции на выбор, доработка одной, 2 круга правок, файлы для печати и веба','5–7 дней','от 8 000 ₽'),('Фирменный стиль','Логотип, цвета, шрифты, графические элементы, 5 носителей, мини‑гайд','2–3 недели','от 25 000 ₽'),('Гайдлайн по готовому логотипу','Правила использования, цвета, шрифты, примеры носителей, 10–15 страниц','1 неделя','от 15 000 ₽'),('Бренд‑исследование','Конкуренты, целевая аудитория, позиционирование, мудборд','3–5 дней','от 7 000 ₽'),('Авторский шрифт для заголовков','Кириллица и латиница, прописные, цифры','от 3 недель','от 20 000 ₽'),('Леттеринг','Надпись или слоган для логотипа, плаката, мерча','2–4 дня','от 4 000 ₽')],
'Книги и журналы':[('Дизайн‑макет издания','Формат, модульная сетка, шрифты, 3–4 типовых разворота','5–7 дней','от 10 000 ₽'),('Вёрстка книги: текст','Сплошной текст, заголовки, сноски, содержание','от 1 недели','от 80 ₽ / стр.'),('Вёрстка книги: иллюстрированная','Иллюстрации, врезки, подписи, сложные развороты','от 2 недель','от 200 ₽ / стр.'),('Вёрстка учебника','Рубрикация, колонтитулы, таблицы, схемы, задания','от 2 недель','от 250 ₽ / стр.'),('Вёрстка журнала','По готовому макету, тексты и фото от заказчика','от 1 недели','от 500 ₽ / полоса'),('Концепция журнала','Обложка, рубрики, сетка, шрифты, 4–5 разворотов','2 недели','от 18 000 ₽'),('Обложка книги','Лицевая сторона','3–4 дня','от 4 000 ₽'),('Развёртка обложки','Лицо, корешок, задняя сторонка, штрихкод, выходные данные','4–5 дней','от 6 000 ₽'),('Подготовка к печати','Проверка файлов, вылеты, цветовой профиль, PDF для типографии','1 день','от 1 500 ₽')],
'Полиграфия и реклама':[('Плакат или афиша','2 варианта, 2 круга правок','2–3 дня','от 3 500 ₽'),('Серия плакатов','3 плаката в одной системе','5–7 дней','от 9 000 ₽'),('Листовка или флаер','Одна или две стороны','1–2 дня','от 2 500 ₽'),('Буклет','2 сгиба, до 6 полос','3–4 дня','от 5 000 ₽'),('Визитка','Две стороны','1 день','от 1 500 ₽'),('Меню','До 4 полос','3–5 дней','от 5 000 ₽'),('Открытка','Лицо и оборот','1–2 дня','от 2 000 ₽'),('Этикетка','Один вариант продукта, файлы для печати','3–4 дня','от 5 000 ₽'),('Упаковка','Дизайн и развёртка коробки','5–7 дней','от 10 000 ₽'),('Мерч','Принт на футболку, шоппер, кружку','1–2 дня','от 2 500 ₽')],
'Сайты и приложения':[('Экран сайта или приложения','Один экран, десктоп или мобайл','1 день','от 2 500 ₽'),('Лендинг','До 7 блоков, десктоп и мобильная версия, макет в Figma','1–2 недели','от 20 000 ₽'),('Сборка лендинга в Framer','По готовому макету, адаптив, анимации','3–5 дней','от 15 000 ₽'),('Интернет‑магазин','Главная, каталог с фильтрами, карточка, корзина, вход','3–4 недели','от 45 000 ₽'),('Мобильное приложение','Исследование, персоны, CJM, прототип, UI‑кит, 10–15 экранов','4–6 недель','от 50 000 ₽'),('Презентация','Дизайн слайдов по готовому тексту, от 10 слайдов','2–4 дня','от 600 ₽ / слайд'),('Оформление соцсетей','Аватар, обложка, 5 шаблонов постов и сторис','3–4 дня','от 6 000 ₽'),('Баннер или пост','Один макет','1 день','от 1 000 ₽')]}
tabs=''.join(f'<button role=tab class="tab{" on" if i==0 else ""}" data-t="p{i}" aria-selected="{"true" if i==0 else "false"}">{k}</button>' for i,k in enumerate(PRICE))
panes=''.join(f'<div class=pane id=p{i}{"" if i==0 else " hidden"}>'+''.join(f'<div class=prow><div class=pn>{a}</div><div class=pd>{b}</div><div class=pt>{c}</div><div class=pp>{d}</div></div>' for a,b,c,d in v)+'</div>' for i,(k,v) in enumerate(PRICE.items()))
packs=[('Старт','Логотип, визитка, аватар и 3 шаблона постов для соцсетей','1–1,5 недели','13 000 ₽',False),('Бренд с нуля','Бренд‑исследование, логотип, фирменный стиль, 6 носителей, гайдлайн','3–4 недели','40 000 ₽',True),('Бренд и сайт','Фирменный стиль и лендинг в его стилистике, сборка в Framer','5–6 недель','52 000 ₽',False),('Книга под ключ','Дизайн‑макет, развёртка обложки, вёрстка до 200 страниц, подготовка к печати','3–4 недели','от 30 000 ₽',False)]
packh=''.join(f'<div class="pack rv{" hot" if h else ""}">{"<span class=badge>Чаще всего выбирают</span>" if False else ""}<h3>{n}</h3><p>{d}</p><div class=pf><span>{t}</span><b>{pr}</b></div><a class="btn{"" if h else " ghost"}" href="#contacts">Обсудить</a></div>' for n,d,t,pr,h in packs)
conds=[('Оплата','50% перед стартом, 50% после согласования макета. Заказы до 5 000 ₽ оплачиваются сразу.'),('Правки','2 круга правок входят в цену, дальше 1 000 ₽ в час.'),('Сроки','Считаются с предоплаты и получения всех материалов. Срочно: +50%.'),('Файлы','Отдаю исходники Figma, InDesign, Illustrator и файлы для печати и веба.')]
steps=[('Бриф','Созваниваемся или переписываемся: задача, аудитория, сроки, бюджет.'),('Исследование','Смотрю конкурентов и аудиторию, собираю референсы и мудборд.'),('Концепция','Показываю идею и 2–3 направления, выбираем одно.'),('Макет','Делаю дизайн в Figma, InDesign или Illustrator, держу вас в курсе.'),('Правки','Два круга правок входят в цену, чтобы всё было как надо.'),('Сдача','Передаю исходники и готовые файлы для печати или публикации.')]
facts=[('4','года','изучала «Издательское дело» в колледже им. Ивана Фёдорова'),('2','диплома','колледж и переподготовка «Цифровой дизайнер» в ВШД НИУ ВШЭ'),('10','кейсов','от книги в твёрдом переплёте до iOS‑приложения'),('6','программ','Figma, InDesign, Illustrator, Photoshop, Framer и нейросети')]

home=f'''
<section class=hero id=top>
 <div class=hl>
  <div class="status rv"><i></i>Открыта к новым проектам</div>
  <h1 class=split>Верстаю книги, придумываю бренды и&nbsp;интерфейсы<span class=dot>.</span></h1>
  <div class="hmeta rv"><div><span>Графический и издательский дизайнер</span><span>Москва · работаю удалённо</span></div>
  <div class=hbtn><a class=btn href="#contacts">Обсудить проект <i>→</i></a><a class="btn ghost" href="#works">Смотреть работы</a></div></div>
 </div>
 <div class="hr rv"><div class=panel><span class=pname>Мария<br>Игнатова</span><span class=pmono>[ дизайнер ]</span></div><div class=cutw><img class=cut src="img/me/cut_bw.png" width=748 height=1400 alt="Мария Игнатова"></div><span class="stk s1">Книги</span><span class="stk s2">Бренды</span><span class="stk s3">Интерфейсы</span></div>
</section>
<div class=mq aria-hidden=true><div class=mqi>{mq}{mq}</div></div>

<section id=works class=blk>
 <div class=bh><h2 class=rv>Портфолио<span class=dot>.</span></h2><p class="side rv">Кейс скажет больше, чем просто слова. Нажмите на&nbsp;работу, чтобы открыть её целиком.</p></div>
 <div class=filters role=tablist><button class="f on" data-f=all>Все</button><button class=f data-f=pub>Издания</button><button class=f data-f=brand>Брендинг</button><button class=f data-f=web>Сайты и приложения</button><button class=f data-f=post>Плакаты</button></div>
 <div class=cards>{cards}</div>
</section>

<section id=about class="blk about">
 <div class="ap rv">{im('me/about.jpg','Мария Игнатова')}</div>
 <div class=at>
  <h2 class=rv>Привет, я&nbsp;Мария<span class=dot>.</span></h2>
  <p class="big rv">Верстаю книги и&nbsp;журналы, придумываю бренды и&nbsp;интерфейсы. Одинаково люблю запах типографии и&nbsp;чистый макет в&nbsp;Figma.</p>
  <p class="mono rv">[ Замечаю висячие строки даже в&nbsp;меню кафе. Исправить могу только свои. ]</p>
  <div class=facts>{"".join(f'<div class=rv><b data-n="{n}">{n}</b><span>{u}</span><p>{d}</p></div>' for n,u,d in facts)}</div>
 </div>
</section>

<section id=prices class=blk>
 <div class=bh><h2 class=rv>Услуги и&nbsp;цены<span class=dot>.</span></h2><p class="side rv">Цены «от»: точную стоимость называю после брифа. В&nbsp;каждую услугу входят исходники и&nbsp;файлы, готовые к&nbsp;печати или публикации.</p></div>
 <div class=tabs role=tablist>{tabs}</div>
 <div class="ptable rv"><div class="prow ph"><div>Услуга</div><div>Что входит</div><div>Срок</div><div>Цена</div></div>{panes}</div>
 <h3 class="sub rv">Пакеты<span>на 15% выгоднее, чем по отдельности</span></h3>
 <div class=packs>{packh}</div>
 <div class=conds>{"".join(f'<div class=rv><b>{a}</b><p>{b}</p></div>' for a,b in conds)}</div>
</section>

<section id=process class=blk>
 <div class=bh><h2 class=rv>Как я работаю<span class=dot>.</span></h2><p class="side rv">Шесть шагов от первого сообщения до готовых файлов. На каждом вы знаете, что происходит.</p></div>
 <ol class=proc>{"".join(f'<li class=rv><span class=sn>{i+1:02d}</span><h3>{t}</h3><p>{d}</p></li>' for i,(t,d) in enumerate(steps))}</ol>
</section>'''

cases=''
for i,s in enumerate(ORDER):
    p=PD[s]; nx=PD[ORDER[(i+1)%len(ORDER)]]
    link=f'<a class="btn ghost" href="{LINKS[s]}" target=_blank rel=noopener>Кейс на deziiign <i>↗</i></a>' if s in LINKS else ''
    cases+=f'''<article class="case{" dkp" if p["dark"] else ""}" id="c-{s}" hidden>
<div class=intro><div class=it1><div class=chips>{"".join(f"<span>{t}</span>" for t in TAGS[s]+[p["year"]])}</div><h1>{p["title"]}<span class=dot>.</span></h1><p class=lead>{p["lead"]}</p><p>{p["para"]}</p>{meta(p["meta"])}
<div class=hbtn><a class=btn href="#c-{s}-body" data-scroll>Смотреть макеты <i>↓</i></a>{link}</div></div>
<div class="it2{" dk" if p["dark"] else ""}">{im(p["cover"],TT(p["title"]))}</div></div>
<div class=body id="c-{s}-body">{"".join(p["body"])}</div>
<div class=cta2><p>Нужно что‑то похожее?</p><a class=btn href="#contacts">Обсудить проект <i>→</i></a></div>
<a class=next href="#{nx["slug"]}"><span>Следующий кейс</span><b>{nx["title"]}<span class=dot>.</span></b><i>→</i></a>
</article>'''

final=f'''<section id=contacts class=final>
 <div class=fin>
  <p class="mono rv">( Контакты )</p>
  <h2 class="huge one rv">Давайте сделаем крутой проект<span class=dot>?</span></h2>
  <p class="big rv">Расскажите о&nbsp;задаче в&nbsp;удобном мессенджере. Отвечу в&nbsp;течение дня и&nbsp;предложу, с&nbsp;чего начать.</p>
  <div class="fbtn rv"><a class="btn light" href="https://t.me/numashka" target=_blank rel=noopener>Написать в Telegram <i>↗</i></a><a class="btn light" href="https://wa.me/79162269480" target=_blank rel=noopener>Написать в WhatsApp <i>↗</i></a><button class="btn ghost light" id=copy data-v="mari.ignatova.05@inbox.ru">mari.ignatova.05@inbox.ru <i>⧉</i></button></div>
  <dl class=frow>
   <div class=rv><dt>Telegram</dt><dd><a href="https://t.me/numashka" target=_blank rel=noopener>@numashka</a></dd></div>
   <div class=rv><dt>WhatsApp</dt><dd><a href="https://wa.me/79162269480" target=_blank rel=noopener>+7 916 226‑94‑80</a></dd></div>
   <div class=rv><dt>Почта</dt><dd><a href="mailto:mari.ignatova.05@inbox.ru">mari.ignatova.05@inbox.ru</a></dd></div>
   <div class=rv><dt>Instagram</dt><dd><a href="https://instagram.com/nuyamashka" target=_blank rel=noopener>@nuyamashka</a></dd></div>
   <div class=rv><dt>Pinterest</dt><dd><a href="https://pin.it/3boJqgMFl" target=_blank rel=noopener>Мои подборки</a></dd></div>
   <div class=rv><dt>Проекты</dt><dd><a href="https://hsedesign.ru/account/numashka" target=_blank rel=noopener>hsedesign.ru/numashka</a></dd></div>
  </dl>
 </div>
 <div class="fimg rv">{im('me/contact.jpg','Мария Игнатова')}</div>
 <div class=fb><span>ИГНАТОВА<span class=dot>.</span> © 2026</span><a href="#top">Наверх ↑</a></div>
</section>'''

css=open('/tmp/build/style2.css').read(); js=open('/tmp/build/app2.js').read()
doc=f'''<!DOCTYPE html>
<html lang=ru><head><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1">
<title>Мария Игнатова — графический и издательский дизайнер</title>
<meta name="claude:search" content="Сайт-портфолио графического и издательского дизайнера: кейсы книг, брендов, плакатов, сайтов и приложения открываются в отдельных окнах, есть услуги с ценами, пакеты, этапы работы и финальный блок с контактами. Тёплый молочный фон, крупная типографика, бордовый акцент, анимации появления. Похоже на лендинг дизайнера-фрилансера.">
<meta name=description content="Мария Игнатова — графический и издательский дизайнер. Книги, журналы, обложки, фирменный стиль, сайты и приложения. Услуги и цены.">
<meta property="og:title" content="Мария Игнатова — дизайнер"><meta property="og:description" content="Верстаю книги, придумываю бренды и интерфейсы."><meta property="og:image" content="img/krug/cover4.jpg">
<link rel=preconnect href="https://fonts.googleapis.com"><link rel=preconnect href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:opsz,wght@14..32,300..600&family=JetBrains+Mono:wght@400&display=swap" rel=stylesheet>
<style>{css}</style></head><body>
<header class=top><a href="#top" class=logo>ИГНАТОВА<span class=dot>.</span></a>
<div class=tc><a href="https://t.me/numashka" target=_blank rel=noopener>Telegram</a><a href="https://wa.me/79162269480" target=_blank rel=noopener>WhatsApp</a><a href="https://pin.it/3boJqgMFl" target=_blank rel=noopener>Pinterest</a><a href="mailto:mari.ignatova.05@inbox.ru">Почта</a></div>
<button class=mb id=mb aria-expanded=false aria-controls=menu>( Меню )</button></header>
<div class=scrim id=scrim hidden></div><nav class=menu id=menu hidden aria-label="Меню"><div class=mhead><span class=mono>Меню</span><button class=mclose id=mclose aria-label="Закрыть меню">×</button></div><ol class=mlist><li><a href="#works"><span class=mn>01</span><span class=mt>Портфолио</span><i>→</i></a></li><li><a href="#about"><span class=mn>02</span><span class=mt>Обо мне</span><i>→</i></a></li><li><a href="#prices"><span class=mn>03</span><span class=mt>Услуги и цены</span><i>→</i></a></li><li><a href="#process"><span class=mn>04</span><span class=mt>Как я работаю</span><i>→</i></a></li><li><a href="#contacts"><span class=mn>05</span><span class=mt>Контакты</span><i>→</i></a></li></ol><div class=mfoot><a class=btn href="#contacts">Обсудить проект <i>→</i></a><div class=mlinks><a href="https://t.me/numashka" target=_blank rel=noopener>Telegram</a><a href="https://wa.me/79162269480" target=_blank rel=noopener>WhatsApp</a><a href="https://pin.it/3boJqgMFl" target=_blank rel=noopener>Pinterest</a><a href="mailto:mari.ignatova.05@inbox.ru">Почта</a></div></div></nav>
<main>{home}</main>
<div class=modal id=modal hidden role=dialog aria-modal=true aria-label="Кейс"><div class=mbar><button class=back id=back>← Вернуться назад</button><a class="btn sm" href="#contacts">Обсудить проект</a></div><div class=mscroll id=mscroll>{cases}</div></div>
{final}
<a class=fab id=fab href="https://t.me/numashka" target=_blank rel=noopener>Написать</a>
<div class=toast id=toast hidden>Почта скопирована</div>
<div class=lb id=lb hidden><img alt=""><button aria-label="Закрыть">×</button></div>
<script>{js}</script></body></html>'''
from nbsp import typo; doc=typo(doc)
open(os.environ.get('OUT','/tmp/site/index.html'),'w').write(doc); print(len(doc))
