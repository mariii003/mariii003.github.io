import json, html
S=json.load(open('/tmp/build/sizes.json'))
R='<span class=dot>.</span>'
def im(src,alt='',cls=''):
    w,h=S[src]
    return f'<img src="img/{src}" width="{w}" height="{h}" alt="{alt}" loading="lazy" class="{cls}">'
def row(srcs,cap=None,dark=False,tight=False):
    items=''.join(f'<div class=it style="flex:{S[s][0]/S[s][1]:.4f}">{im(s)}</div>' for s in srcs)
    c=f'<figcaption>{cap}</figcaption>' if cap else ''
    return f'<figure class="row{" dk" if dark else ""}{" n"+str(len(srcs))}">{"<div class=r>"+items+"</div>"}{c}</figure>'
def rows(rr,cap=None,dark=False):
    inner=''.join('<div class=r>'+''.join(f'<div class=it style="flex:{S[s][0]/S[s][1]:.4f}">{im(s)}</div>' for s in r)+'</div>' for r in rr)
    c=f'<figcaption>{cap}</figcaption>' if cap else ''
    return f'<figure class="row multi{" dk" if dark else ""}">{inner}{c}</figure>'
def text(t,p=None,tag=None):
    return f'<div class=txt>{"<div class=tag>"+tag+"</div>" if tag else ""}<h2>{t}{R}</h2>{"<p>"+p+"</p>" if p else ""}</div>'
def cols(items,n=None):
    n=n or len(items)
    return f'<div class="cols c{n}">'+''.join(f'<div><div class=tag>{a}</div><p>{b}</p></div>' for a,b in items)+'</div>'
def note(lbl,t):
    return f'<div class=note><div class=tag>{lbl}</div><p class=lead>{t}</p></div>'
def meta(rows_):
    return '<dl class=meta>'+''.join(f'<div><dt>{a}</dt><dd>{b}</dd></div>' for a,b in rows_)+'</dl>'

P=[]  # projects
def proj(slug,num,sec,kind,title,lead,para,mrows,cover,card,body,dark=False,year=''):
    P.append(dict(slug=slug,num=num,sec=sec,kind=kind,title=title,lead=lead,para=para,meta=mrows,cover=cover,card=card,body=body,dark=dark,year=year))

# ---- 001
proj('krug','01','001','Книга','Круг','Нулевой километр жизни',
 'Визуальное исследование формы, с&nbsp;которой всё начинается и&nbsp;к&nbsp;которой всё возвращается. От первых человеческих жестов до интерфейсов и&nbsp;предметов повседневности.<br><br>Главный приём: каждая иллюстрация вписана в&nbsp;круг. Книга сама становится тем, о&nbsp;чём рассказывает.',
 [('Формат','246 × 240 мм'),('Переплёт','твёрдый, 7БЦ'),('Шрифты','Book Antiqua 12/14, Noto Serif'),('Статус','ВШД НИУ ВШЭ, 2025')],
 'krug/book.jpg','krug/cover4.jpg',
 [row(['krug/cover4.jpg'],'Обложка',dark=True),
  row(['krug/cover2.jpg','krug/cover3.jpg'],'Обложка в разных ракурсах',dark=True),
  text('Каждая иллюстрация вписана в&nbsp;круг','Сквозная нумерация иллюстраций, подписи в&nbsp;одну строку под кругом. Шмуцтитулы набраны в&nbsp;112&nbsp;пт и&nbsp;отбивают главы: «Круг как начало всего», «Сакральная геометрия», «Эмоции и&nbsp;атмосфера», «Форма следует за&nbsp;функцией».'),
  row(['krug/s20.jpg'],'Шмуцтитул «Значение круга»',dark=True),
  rows([['krug/s15.jpg','krug/s18.jpg'],['krug/s22.jpg','krug/s25.jpg']],'Развороты глав',dark=True),
  row(['krug/s30.jpg'],'Шмуцтитул «Эмоции и атмосфера»',dark=True),
  rows([['krug/s28.jpg','krug/s32.jpg'],['krug/s35.jpg','krug/s36.jpg']],'Иллюстративные и текстовые развороты',dark=True),
  row(['krug/s40.jpg'],'Разворот с оптической иллюзией',dark=True),
  rows([['krug/s41.jpg','krug/s43.jpg'],['krug/s45.jpg','krug/s47.jpg']],'«Форма следует за функцией» и финал книги',dark=True)],dark=True,year='2025')

proj('books','02','001','Книги и учебники','Как я делаю книгу','Аппарат книги и вёрстка',
 'Я выпускница «Издательского дела»: собираю книгу целиком, от формата и&nbsp;сетки до&nbsp;файла для типографии. Титул, шмуцтитулы, колонтитулы, таблицы и&nbsp;выходные сведения для меня такая&nbsp;же часть дизайна, как обложка.',
 [('Проекты','«Анна Ахматова», «Магия растений», Иттен, учебник «Великобритания»'),('Где','колледж им. Ивана Фёдорова')],
 'books/akh.jpg','books/akh.jpg',
 ['<ol class=steps>'+''.join(f'<li><span class=tag>0{i+1}</span>{t}</li>' for i,t in enumerate(['Формат и&nbsp;модульная сетка','Шрифтовая пара и&nbsp;стили','Аппарат книги: титулы, колонтитулы, колонцифры','Вёрстка, иллюстрации, таблицы','Висячие строки, переносы, коридоры','Допечатная подготовка: CMYK, вылеты, PDF/X']))+'</ol>',
  row(['books/akh.jpg','books/goro.jpg'],'«Анна Ахматова: сквозь время и испытания»: авантитул и титул · «Магия растений»: шмуцтитул'),
  row(['books/tit.jpg','books/itten.jpg','books/luna.jpg'],'Переводной титул и контртитул · Иттен, многоколонник · лунный календарь')],year='2022–2025')

proj('album','03','001','Фотоальбом · диплом','С любовью из&nbsp;2024','Биографический фотоальбом',
 'Дипломный проект о&nbsp;том, как текст подстраивается под фотографии. Год разложен по&nbsp;месяцам: у&nbsp;каждого свой календарь с&nbsp;отмеченным днём, коллажи, цитаты и&nbsp;короткие заметки. Макет сделан шаблоном, его можно собрать под любого заказчика.',
 [('Формат','210 × 210 мм, переплёт'),('Структура','хронология по месяцам'),('Статус','диплом, колледж им. Ивана Фёдорова, 2025')],
 'album/a0.jpg','album/a2.jpg',
 [rows([['album/a0.jpg','album/a1.jpg'],['album/a2.jpg','album/a3.jpg'],['album/a4.jpg','album/a5.jpg']],'Обложка с QR‑кодом и развороты месяцев: календарь, полароиды, плёнка, цитаты'),
  text('Как я работаю с&nbsp;фотографией','Это мои личные альбомы. Фотографии для меня такой&nbsp;же материал, как текст: собираю из&nbsp;них ритм разворота, крупный кадр и&nbsp;серию мелких, цветовые пары, воздух между ними.'),
  rows([['album/c1.jpg','album/c2.jpg','album/c3.jpg'],['album/c4.jpg','album/c5.jpg']],'Альбомы MEMORIES и «Коллекционируй моменты, а не вещи»')],year='2025')

# ---- 002
P2='#4C2F69'
kklogo=(f'<div class="kk">'
 f'<div class=k1 style="background:#FFFEEC;color:{P2}">К(&nbsp;&nbsp;)КОН<span>#FFFEEC</span></div>'
 f'<div class=k2 style="background:{P2};color:#FFFEEC">К(&nbsp;)КОН<span>#4C2F69</span></div>'
 f'<div class=k3 style="background:#CEB7EF;color:{P2}"><b>К(&nbsp;<i>подушка</i>&nbsp;)КОН</b><b>К(&nbsp;<i>маска</i>&nbsp;)КОН</b><span>#CEB7EF · Inter</span></div></div>')
proj('kokon','04','002','Бренд с&nbsp;нуля','К&nbsp;(&nbsp;)&nbsp;КОН','Твой личный сон в&nbsp;полёте',
 'Система аксессуаров для сна в&nbsp;самолёте: маски, подушки, органайзеры, мерч и&nbsp;косметика. Скобки в&nbsp;логотипе обнимают пространство внутри слова, как кокон обнимает человека.',
 [('Сделано','исследование, платформа, логотип, стиль, 30+ носителей'),('Шрифт','Inter'),('Статус','учебный проект, ВШД НИУ ВШЭ')],
 'kokon/cover.jpg','kokon/cover.jpg',
 [text('Сначала разобраться, потом рисовать'),
  cols([('01 Конкуренты','<b>Прямые:</b> Cabeau, Samsonite, Xiaomi, Miniso, Routemark.<br><b>Косвенные:</b> бренды сна, багажа, lifestyle‑марки для путешествий.'),
   ('02 Аудитория','Бизнес‑путешественник, 28–40: недосып.<br>Осознанный турист, 25–35: некрасивые аксессуары.<br>Семья с&nbsp;детьми: ребёнок не&nbsp;спит.<br>Инстаграм‑эстет, 20–28: нет красивого контента.'),
   ('03 Потребности','<b>Функция:</b> поддержка шеи, компактность, гигиена, простота.<br><b>Эмоция:</b> защищённость, «свой кокон», спокойствие.'),
   ('04 УТП','Эффект кокона: закрытое личное пространство. Наборы, а&nbsp;не&nbsp;одиночные товары. Мягкие ткани. Не&nbsp;travel gear, а&nbsp;ритуал заботы.')]),
  note('Вывод','Рынок перегружен функциональными продуктами, но&nbsp;никто не&nbsp;закрывает весь сценарий комфорта в&nbsp;перелёте. «Кокон» может стать первым'+R),
  text('Скобки вместо «О» обнимают пустоту','Расширенная версия логотипа: внутри скобок оказывается сам носитель. Тёмно‑фиолетовый, бежевый, лаванда и&nbsp;жёлтый; Inter Medium для заголовков и&nbsp;Light Italic для акцентов.'),
  kklogo,
  row(['kokon/logo.jpg','kokon/assoc.jpg'],'Варианты логотипа · ассоциации и образы'),
  row(['kokon/n1.jpg','kokon/n2.jpg','kokon/n3.jpg','kokon/n4.jpg'],'Худи, свитшот, чемоданы'),
  row(['kokon/pillow.jpg','kokon/photo.jpg'],'Подушка «в облаках» · фотостиль'),
  rows([['kokon/m1.jpg','kokon/m7.jpg'],['kokon/m5.jpg','kokon/m3.jpg']],'В аэропорту · реклама на остановке · мерч · подушка‑капюшон')],year='2025')

proj('efir','05','002','Фирменный стиль + шрифт','Эфир','Музыка обретает форму',
 'Стиль для музыкального магазина, где инструменты становятся арт‑объектами. Чтобы дать звуку видимую форму, я&nbsp;нарисовала авторский шрифт: тонкие линии похожи на&nbsp;струны, а&nbsp;точки на&nbsp;эквалайзер.',
 [('Сделано','логотип, шрифт, плакаты, витрины, мерч'),('Палитра','чёрный, белый, красный'),('Статус','экзамен, ВШД НИУ ВШЭ, 2025')],
 'efir/win.jpg','efir/win.jpg',
 [text('От винила и&nbsp;струн к&nbsp;собственному шрифту'),
  '<div class="cols c4 pics">'+''.join(f'<div>{im(s)}<div class=tag>{t}</div><p>{d}</p></div>' for s,t,d in [('efir/pr2.jpg','01 Концепция','«Чтим традиции, но&nbsp;смотрим в&nbsp;будущее»: место, где можно подержать легендарный винил.'),('efir/pr3.jpg','02 Образы','Пластинка, звуковая волна, клавиши, гриф. Из&nbsp;них выросли линии и&nbsp;точки.'),('efir/pr5.jpg','03 Первый шрифт','Акцидентный шрифт из&nbsp;нот и&nbsp;звуковой дорожки, проверка на&nbsp;светлом и&nbsp;тёмном.'),('efir/pr7.jpg','04 Первый плакат','«Здесь будет музыка»: шрифт и&nbsp;волны в&nbsp;одной композиции.')])+'</div>',
  note('Итог процесса','Первая версия была слишком декоративной. В&nbsp;финале остались только линии и&nbsp;точки: шрифт читается и&nbsp;звучит'+R),
  row(['efir/abc.jpg'],'Алфавит акцидентного шрифта «Эфир», кириллица',dark=True),
  text('Струны вместо засечек, эквалайзер вместо точек','Буквы прорезают тонкие линии, как струны или лучи света. Точки стоят на&nbsp;них как ползунки эквалайзера. Шрифт работает в&nbsp;заголовках, логотипе и&nbsp;на&nbsp;мерче, а&nbsp;для текста взят спокойный гротеск.'),
  row(['efir/logo.jpg','efir/muz.jpg'],'Логотип',dark=True),
  row(['efir/win1.jpg','efir/win.jpg'],'Витрины магазина',dark=True),
  row(['efir/vin1.jpg','efir/vin2.jpg'],'Винил «Найди свой звук» и «Резонанс»',dark=True),
  row(['efir/cds.jpg','efir/flyer.jpg','efir/card.jpg'],'CD · флаеры · визитка',dark=True),
  text('Ты блюз? Ты бит? Ты сцена','Серия из&nbsp;трёх плакатов: каждый задаёт вопрос и&nbsp;зовёт найти свой звук.'),
  row(['efir/tb1.jpg','efir/tb2.jpg','efir/tb3.jpg'],'Рекламная кампания',dark=True),
  rows([['efir/afisha.jpg','efir/tees.jpg'],['efir/bag.jpg','efir/bottles.jpg']],'Штендер «Ночь, когда гитара поёт» · футболки · пакет · бутылки',dark=True)],dark=True,year='2025')

proj('posters','06','002','Плакаты','Плакаты','Клуб отдыха · Всё имеет конец · English book club',
 'Три серии с&nbsp;разным характером: типографика с&nbsp;людьми, «гуляющими» по&nbsp;буквам; экспериментальная ручная графика; кинематографичные афиши для читательского клуба.',
 [('Серии','3'),('Формат','A4 / A2'),('Статус','учебные проекты, ВШД НИУ ВШЭ')],
 'posters/end2.jpg','posters/rest.jpg',
 [text('Клуб отдыха','Серия о&nbsp;путешествиях в&nbsp;духе туристических брендов. Эксперимент с&nbsp;типографикой: люди «гуляют» по&nbsp;буквам, а&nbsp;слова BREAK, SLOOOW и&nbsp;WORK становятся частью пейзажа.',tag='(a) Серия плакатов'),
  row(['posters/rest.jpg','posters/rest1.jpg','posters/rest2.jpg'],'Плакаты в среде и анфас'),
  text('Всё имеет конец','Серия по&nbsp;мотивам песни группы «Дайте танк&nbsp;(!)». Фактуры сделаны руками: помада, тушь и&nbsp;строительная сетка, затем отсканированы. О&nbsp;хрупкости финала и&nbsp;о&nbsp;том, что за&nbsp;ним начинается новое.',tag='(b) Экспериментальная графика · 8 плакатов A4'),
  rows([[f'posters/end{i}.jpg' for i in range(1,5)],[f'posters/end{i}.jpg' for i in range(5,9)]],'Восемь плакатов серии',dark=True),
  text('English book club','Плакаты для читательского клуба магазина «Эфир», посвящённые «Унесённым ветром». Кинематографичные композиции и&nbsp;крупная типографика настраивают на&nbsp;разговор о&nbsp;большой любви.',tag='(c) Реклама мероприятия'),
  row(['posters/gw.jpg','posters/gw1.jpg'],None),row(['posters/gw2.jpg','posters/gw3.jpg'],'Афиша и три плаката')],year='2025')

proj('logos','07','002','Логотипы','Логотипы','Три знака для разных характеров',
 'Знак, палитра и&nbsp;проверка на&nbsp;носителях: студия йоги, цветочный магазин и&nbsp;бренд диетического питания.',
 [('Бренды','Mantra · Люби цветы · Баланс')],
 'logos/flowers.jpg','logos/mantra_bags.jpg',
 ['<div class="cols c3 logos">'+''.join(f'<div><div class=tag>{t}</div><div class=lg>{im(lg)}</div><div class=sw>'+''.join(f'<i style="background:{c}"></i>' for c in cs)+f'<span>{" · ".join(cs)}</span></div></div>' for t,lg,cs in [('Mantra · студия йоги','logos/mantra.jpg',['#255734','#FFFFFF']),('Люби цветы · цветочный магазин','logos/flowers.jpg',['#E764A5','#587032','#FFBCBB']),('Баланс · диетическое питание','logos/balance.jpg',['#7CB8DB','#4E6E5D','#FFFFFF'])])+'</div>',
  row(['logos/mantra_bags.jpg','logos/flowers_card.jpg','logos/flowers_sign.jpg']),row(['logos/balance_cover.jpg'],'Пакеты Mantra · карточки и вывеска «Люби цветы» · презентация франшизы «Баланс»')],year='2024–2025')

money=''.join(f'<div style="flex:{n};background:{bg};color:{fg}"><b>{v}%</b><span>{t}</span></div>' for v,t,n,bg,fg in [(60,'Прямая помощь приютам',6,'#2B2B2B','#fff'),(25,'Организация',3,'#C4D9C5','#111'),(10,'Образование',2,'#C4D9C5','#111'),(5,'Adopt',1.3,'#C4D9C5','#111')])
proj('fest','08','002','Adopt · лендинг','Добро пожаловать в&nbsp;семью','Благотворительный фестиваль',
 'Фестиваль Adopt: здесь знакомятся с&nbsp;собаками из&nbsp;приютов и&nbsp;забирают их домой. Лендинг продаёт не&nbsp;«животных», а&nbsp;будущих членов семьи и&nbsp;честно показывает, куда идут деньги.',
 [('Сделано','концепция, тексты, лендинг, адаптив, мерч'),('Стиль','линейные собаки, шалфейный'),('Статус','учебный проект, ВШД НИУ ВШЭ, 2025')],
 'fest/hero.jpg','fest/tab.jpg',
 [row(['fest/max.jpg','fest/zhu.jpg','fest/maya.jpg'],'Истории Макса, Жули и Майи: был, встретил, сейчас'),
  text('Для собаки дом там, где её человек'),
  cols([('JTBD 01 · будущий хозяин','Найти компаньона, который впишется в&nbsp;мой образ жизни.<br><br><b>Решение:</b> показывать готовых членов семьи с&nbsp;понятным характером.'),('JTBD 02 · помощник','Почувствовать, что сделал хорошее дело и&nbsp;это заметно.<br><br><b>Решение:</b> показать, как билет меняет жизнь животного.'),('JTBD 03 · семья','Провести насыщенный день с&nbsp;близкими в&nbsp;безопасном месте.<br><br><b>Решение:</b> подробная программа: лекции, мастер‑классы, концерт.')]),
  f'<div class=money><div class=tag>Куда идут деньги с&nbsp;билета</div><div class=bars>{money}</div></div>',
  row(['fest/z1.jpg','fest/z2.jpg','fest/z3.jpg'],'Зоны фестиваля: знакомства, ветуголок, детский городок'),
  row(['fest/money.jpg','fest/tix.jpg'],'Прозрачность взносов · три тарифа: «Стандартный», «Забота», «Надежда»'),
  rows([['fest/tab.jpg','fest/lap.jpg'],['fest/cans.jpg','fest/badge.jpg','fest/tote.jpg']],'Планшет и ноутбук · банки, бейдж и шопер с фразами фестиваля')],year='2025')

flow=''.join(f'<li{" class=on" if i in (4,9) else ""}><span>{t}</span><i>{i+1:02d}</i></li>' for i,t in enumerate(['Главная','Поиск','Список','Карточка','В корзину','Корзина','Вход','Оформление','Оплата','Готово']))
proj('shop','09','002','Adopt · интернет‑магазин','Adopt','Интернет‑магазин товаров для животных',
 'Корма, лежанки, амуниция и&nbsp;ветаптека в&nbsp;одном месте. Задача: убрать всё, что мешает купить. От главной до&nbsp;оплаты пользователь проходит 10&nbsp;понятных шагов.',
 [('Сделано','анализ, user flow, сайт, UI‑кит, прототип'),('Инструмент','Figma'),('Статус','учебный проект, ВШД НИУ ВШЭ, 2026')],
 'shop/mac.jpg','shop/comp.jpg',
 [text('Проблема не&nbsp;в&nbsp;ассортименте, а&nbsp;в&nbsp;том, как его найти'),
  cols([('01 Контекст','Товары для животных всё чаще покупают онлайн. Магазинов много, но&nbsp;у&nbsp;большинства перегруженная структура.'),('02 Боли','Сложная навигация<br>Перегруженные карточки<br>Долгое оформление<br>Нет поддержки при выборе'),('03 Аудитория','<b>Новые владельцы:</b> не&nbsp;знают, что выбрать.<br><b>Опытные:</b> ищут бренд.<br><b>Постоянные:</b> ценят скорость.'),('04 Решение','Понятные категории<br>Короткий user flow<br>Подсказки на&nbsp;каждом этапе<br>Избранное и&nbsp;повторный заказ')]),
  f'<div class=flow><div class=tag>User flow: 10 шагов от входа до покупки</div><ol>{flow}</ol></div>',
  f'<div class=split><div class=txt><h2>Главная и&nbsp;каталог{R}</h2><p>Главная ведёт сразу к&nbsp;делу: распродажа, категории месяца, популярные товары и&nbsp;хиты. Страница категории повторяет ту&nbsp;же логику, поэтому человек не&nbsp;учится заново.</p></div><div class=tall>{im("shop/home.jpg")}</div></div>',
  row(['shop/list.jpg','shop/card.jpg'],'Каталог · карточка товара: галерея, выбор параметров, одна главная кнопка'),
  text('Окна вместо новых страниц','Регистрация, вход, избранное и&nbsp;корзина открываются поверх страницы. Человек не&nbsp;теряет, где был, и&nbsp;возвращается к&nbsp;покупкам в&nbsp;один клик.'),
  row(['shop/reg.jpg','shop/cart.jpg'],'Регистрация · корзина с итогом заказа'),
  text('Собрано из&nbsp;компонентов','Шапка, карточка, кнопки, счётчики и&nbsp;блок заказа сделаны как компоненты в&nbsp;Figma, поэтому новые страницы собираются быстро и&nbsp;выглядят одинаково.'),
  row(['shop/mac.jpg','shop/comp.jpg'],'Сайт на ноутбуке · UI‑кит')],year='2026')

pp=[('Аня, 19','студентка','«Хочу находить небанальные места для фото». Навигатор ведёт по&nbsp;серым улицам.'),('Максим, 32','офисный работник','«После работы нужен быстрый способ переключиться». Нет времени строить маршрут.'),('Елена, 29','мама в&nbsp;декрете','«Хочу гулять с&nbsp;коляской по&nbsp;ровным маршрутам». Страх тупиков и&nbsp;лестниц.')]
pb=['Сложно найти интересный маршрут в&nbsp;разную погоду','Страх заблудиться и&nbsp;нет ориентиров','Хочется делиться впечатлениями и&nbsp;сохранять места']
sl=['Каталог с&nbsp;фильтрами по&nbsp;погоде, сложности и&nbsp;времени','Пошаговая навигация и&nbsp;офлайн‑карты','Профиль с&nbsp;историей прогулок и&nbsp;фото точек']
proj('routes','10','002','Мобильное приложение','МоиМаршруты','Приложение для осознанных прогулок',
 'iOS‑приложение, которое помогает быстро найти, проложить и&nbsp;сохранить пеший или велосипедный маршрут по&nbsp;Москве. Обычная прогулка превращается в&nbsp;маленькое путешествие.',
 [('Сделано','исследование, персоны, user flow, UI, UI‑кит, прототип'),('Инструмент','Figma'),('Статус','учебный проект, ВШД НИУ ВШЭ, 2026')],
 'mm/poster.jpg','mm/banner.jpg',
 ['<div class=txt><h2>Где самый красивый закат?<br>Куда сходить поесть с&nbsp;видом на&nbsp;город<span class=dot>?</span></h2></div>',
  '<div class="cols c3">'+''.join(f'<div><div class=tag>Проблема 0{i+1}</div><p>{pb[i]}</p><div class=tag>Решение 0{i+1}</div><p>{sl[i]}</p></div>' for i in range(3))+'</div>',
  '<div class="cols c3 cards">'+''.join(f'<div><h3>{n}</h3><div class=tag>{r}</div><p>{q}</p></div>' for n,r,q in pp)+'</div>',
  text('Ни у&nbsp;кого нет готовых маршрутов и&nbsp;истории прогулок','Я сравнила приложение с&nbsp;картами и&nbsp;спортивными трекерами по&nbsp;четырём функциям. Готовые маршруты были только у&nbsp;трекеров, а&nbsp;историю прогулок не&nbsp;делал никто. Это и&nbsp;стало основой продукта.'),
  row(['mm/comp.jpg','mm/quotes.jpg'],'Анализ конкурентов · запросы пользователей'),
  row(['mm/flow.jpg'],'User flow'),
  rows([['mm/onboard.jpg','mm/screens.jpg'],['mm/auth.jpg','mm/camera.jpg','mm/feats.jpg']],'Онбординг · главный экран и карта · вход по номеру · камера · история и достижения'),
  text('Тёплый коралл и&nbsp;фиолетовый акцент','Спокойный белый и&nbsp;коралл, яркий фиолетовый для действий. Шрифт Inter в&nbsp;трёх начертаниях. Все элементы собраны в&nbsp;UI‑кит, чтобы приложение можно было развивать.'),
  rows([['mm/uikit.jpg'],['mm/type.jpg','mm/enjoy.jpg']],'UI‑кит · типографика · рекламный баннер')],year='2026')

# ---------- render
def card(p,big=False):
    return (f'<a class="card{" big" if big else ""}{" dk" if p["dark"] else ""}" href="#{p["slug"]}">'
      f'<div class=ph>{im(p["card"],html.unescape(p["title"]))}</div>'
      f'<div class=cap><span class=tag>({p["num"]}) {p["kind"]}</span><h3>{p["title"]}{R}</h3><p>{p["lead"]}</p></div></a>')
s1=[p for p in P if p['sec']=='001']; s2=[p for p in P if p['sec']=='002']
FIG='<svg viewBox="0 0 120 120"><rect width="120" height="120" rx="26" fill="#1E1E1E"/><g transform="translate(40,22)"><path d="M10 0h10v20H10a10 10 0 0 1 0-20z" fill="#F24E1E"/><path d="M20 0h10a10 10 0 0 1 0 20H20z" fill="#FF7262"/><path d="M10 20h10v20H10a10 10 0 0 1 0-20z" fill="#A259FF"/><circle cx="30" cy="30" r="10" fill="#1ABCFE"/><path d="M10 40h10v10a10 10 0 1 1-10-10z" fill="#0ACF83"/></g></svg>'
FRM='<svg viewBox="0 0 120 120"><rect width="120" height="120" rx="26" fill="#111"/><path d="M38 28h44v22H60zM38 50h22l22 22H60v22L38 72z" fill="#fff"/></svg>'
AIX='<svg viewBox="0 0 120 120"><rect width="120" height="120" rx="26" fill="#7A1F23"/><path d="M60 26c3 20 14 31 34 34-20 3-31 14-34 34-3-20-14-31-34-34 20-3 31-14 34-34z" fill="#FCFCFA"/></svg>'
def ADB(bg,fg,t): return f'<svg viewBox="0 0 120 120"><rect width="120" height="120" rx="26" fill="{bg}"/><text x="60" y="77" text-anchor="middle" font-family="Inter,sans-serif" font-weight="600" font-size="46" fill="{fg}">{t}</text></svg>'
tools=[('Figma',FIG,'Интерфейсы сайтов и&nbsp;приложений, UI‑киты, интерактивные прототипы'),('InDesign',ADB('#49021F','#FF3366','Id'),'Вёрстка книг, журналов и&nbsp;учебников, подготовка к&nbsp;печати'),('Illustrator',ADB('#330000','#FF9A00','Ai'),'Логотипы, авторские шрифты и&nbsp;леттеринг, иллюстрации, упаковка'),('Photoshop',ADB('#001E36','#31A8FF','Ps'),'Обработка фото, коллажи, мокапы, плакаты'),('Framer',FRM,'Сборка и&nbsp;публикация сайтов с&nbsp;анимацией'),('Нейросети',AIX,'Идеи, мудборды, генерация изображений')]

home=f'''<section class="view home" id="v-home">
<div class=hero>
 <div class=ht><div class=tag>Портфолио 2026 · Москва</div><h1>Графический<br>и издательский<br>дизайнер{R}</h1><p class=mono>[ Книги, журналы, обложки, айдентика,<br>&nbsp;&nbsp;веб и мобильные интерфейсы ]</p>
 <nav class=jump><a href="#works">(001) Издательский дизайн</a><a href="#works2">(002) Брендинг и digital</a></nav></div>
 <div class=hp><div class=p2>{im('me/night.jpg','Мария Игнатова')}</div><div class=p1>{im('me/hero.jpg','Мария Игнатова')}</div></div>
</div>
<div class=sec id=works><div class=tag>(001)</div><h2 class=big>Издательский дизайн{R}</h2><p class=sub>Книги · фотоальбомы · учебники</p></div>
<div class=grid>{card(s1[0],True)}{''.join(card(p) for p in s1[1:])}</div>
<div class=sec id=works2><div class=tag>(002)</div><h2 class=big>Брендинг и&nbsp;digital{R}</h2><p class=sub>Айдентика · шрифт · плакаты · сайты · приложения</p></div>
<div class=grid>{card(s2[0])}{card(s2[1])}{card(s2[6],True)}{card(s2[2])}{card(s2[5])}{card(s2[4])}{card(s2[3])}</div>
<div class=about id=about>
 <div class=ap>{im('me/about.jpg','Мария Игнатова')}</div>
 <div class=at><div class=tag>Обо мне</div><p class=manifest>Я Мария. Верстаю книги и&nbsp;журналы, придумываю бренды и&nbsp;интерфейсы{R} Одинаково люблю запах типографии и&nbsp;чистый макет в&nbsp;Figma{R}</p>
 <p class=mono>[ Замечаю висячие строки даже в&nbsp;меню кафе.<br>&nbsp;&nbsp;Исправить могу только свои. ]</p>
 <div class="cols c2"><div><div class=tag>Образование</div><p>Колледж им. Ивана Фёдорова, «Издательское дело»<br>ВШД НИУ ВШЭ, «Цифровой дизайнер»</p></div><div><div class=tag>Делаю</div><p>Книги, журналы, обложки, айдентика, сайты и&nbsp;приложения</p></div></div></div>
</div>
<div class=tools><h2>В&nbsp;чём работаю{R}</h2><div class=tg>{"".join(f'<div>{ic}<h3><span class=tag>0{i+1}</span>{n}</h3><p>{d}</p></div>' for i,(n,ic,d) in enumerate(tools))}</div><p class=mono>А ещё: типографика, допечатная подготовка, UX‑исследования</p></div>
</section>'''

pv=''
for i,p in enumerate(P):
    nx=P[(i+1)%len(P)]
    pv+=f'''<section class="view proj{" dkp" if p["dark"] else ""}" id="v-{p["slug"]}" hidden>
<div class=intro><div class=it1><a class=back href="#works">← Все проекты</a><div class=tag>({p["num"]}) {p["kind"]}</div><h1>{p["title"]}{R}</h1><p class=lead>{p["lead"]}</p><p>{p["para"]}</p>{meta(p["meta"])}</div>
<div class="it2{" dk" if p["dark"] else ""}">{im(p["cover"],html.unescape(p["title"]))}</div></div>
<div class=body>{"".join(p["body"])}</div>
<a class=next href="#{nx["slug"]}"><span class=tag>Следующий проект</span><span class=nt>{nx["title"]}{R}</span><span class=ar>→</span></a>
</section>'''

contacts=f'''<footer id=contacts><div class=ct><h2 class=big>Давайте<br>поработаем<br>вместе{R}</h2>
<dl class=crow><div><dt>Почта</dt><dd><a href="mailto:mari.ignatova.05@inbox.ru">mari.ignatova.05@inbox.ru</a></dd></div><div><dt>Telegram</dt><dd><a href="https://t.me/numashka">@numashka</a></dd></div><div><dt>Instagram</dt><dd><a href="https://instagram.com/nuyamashka">@nuyamashka</a></dd></div><div><dt>Проекты</dt><dd><a href="https://hsedesign.ru/account/numashka">hsedesign.ru/account/numashka</a></dd></div></dl>
<p class=mono>Открыта к&nbsp;проектам и&nbsp;стажировкам</p></div><div class=cp>{im('me/contact.jpg','Мария Игнатова')}</div>
<div class=fb><span>[ Мария Игнатова ]</span><span>© 2026</span></div></footer>'''

css=open('/tmp/build/style.css').read(); js=open('/tmp/build/app.js').read()
doc=f'''<!DOCTYPE html>
<html lang=ru><head><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1">
<title>Мария Игнатова — графический и издательский дизайнер</title>
<meta name="claude:search" content="Сайт-портфолио графического и издательского дизайнера: книги, фотоальбомы, айдентика, плакаты, сайты и мобильные приложения. Светлая страница с крупной типографикой, карточками проектов и отдельными страницами кейсов с разворотами и мокапами. Похоже на личный сайт дизайнера или Behance-кейс.">
<meta name=description content="Мария Игнатова — графический и издательский дизайнер. Книги, журналы, обложки, айдентика, веб и мобильные интерфейсы.">
<meta property="og:title" content="Мария Игнатова — дизайнер"><meta property="og:image" content="img/krug/cover4.jpg">
<link rel=preconnect href="https://fonts.googleapis.com"><link rel=preconnect href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:opsz,wght@14..32,300..600&family=JetBrains+Mono:wght@400&display=swap" rel=stylesheet>
<style>{css}</style></head><body>
<header class=top><a href="#" class=logo>[ Мария Игнатова ]</a><nav><a href="#works">Работы</a><a href="#about">Обо мне</a><a href="#contacts">Контакты</a></nav></header>
<main>{home}{pv}</main>{contacts}
<div class=lb id=lb hidden><img alt=""><button aria-label="Закрыть">×</button></div>
<script>{js}</script></body></html>'''
open('/tmp/site/index.html','w').write(doc)
print(len(doc))
