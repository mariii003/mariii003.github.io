from PIL import Image
import json, os
U='/mnt/user-data/uploads/'
M={131:'8db36b42',132:'d64c483b',133:'1a4ace38',134:'7c6d1402',135:'2def250a',136:'3bd9feb5',137:'c4daa477',138:'6ce6c54d',139:'bcc5f047',140:'592fce7a',142:'f791fe0f'}
os.makedirs('/tmp/site/img/ocean',exist_ok=True)
s=json.load(open('/tmp/build/sizes.json'))
for n,h in M.items():
    im=Image.open(f'{U}{h}-_______________{n}_.png').convert('RGB')
    if n==134: im=im.crop((491,103,1788,1020))
    else: im=im.crop((2,2,im.width-2,im.height-2))
    im.save(f'/tmp/site/img/ocean/o{n}.jpg',quality=88,progressive=True)
    s[f'ocean/o{n}.jpg']=list(im.size)
json.dump(s,open('/tmp/build/sizes.json','w'))
d=open('/tmp/build/data.py').read()
old_a="  row(['books/akh.jpg','books/goro.jpg'],'«Анна Ахматова: сквозь время и испытания»: авантитул и титул · «Магия растений»: шмуцтитул'),\n  row(['books/tit.jpg','books/itten.jpg','books/luna.jpg'],'Переводной титул и контртитул · Иттен, многоколонник · лунный календарь')]"
assert old_a in d
new_a=("  row(['books/akh.jpg'],'«Анна Ахматова: сквозь время и испытания»: авантитул и титул'),\n"
 "  row(['books/tit.jpg','books/itten.jpg'],'Переводной титул и контртитул · Иттен, многоколонник'),\n"
 "  text('Электронное издание «Мировой океан»','Интерактивный PDF о&nbsp;морских обитателях для юных исследователей: кликабельное оглавление, кнопки навигации по&nbsp;изданию, памятка и&nbsp;тест в&nbsp;конце.',tag='E‑book'),\n"
 "  row(['ocean/o133.jpg','ocean/o135.jpg'],'Разворот-обращение · введение'),\n"
 "  row(['ocean/o134.jpg','ocean/o131.jpg'],'Кликабельное оглавление · навигация по&nbsp;изданию: назад, содержание, вперёд'),\n"
 "  rows([['ocean/o136.jpg','ocean/o137.jpg','ocean/o140.jpg'],['ocean/o138.jpg','ocean/o139.jpg']],'Свойства вод, Тихий океан, обитатели Индийского океана, морские выдры, Атлантика'),\n"
 "  row(['ocean/o132.jpg','ocean/o142.jpg'],'Памятка юного исследователя · интерактивный тест')]")
d=d.replace(old_a,new_a)
d=d.replace("«Анна Ахматова», «Магия растений», Иттен, учебник «Великобритания»","«Анна Ахматова», Иттен, учебник «Великобритания», e‑book «Мировой океан»")
open('/tmp/build/data.py','w').write(d)
