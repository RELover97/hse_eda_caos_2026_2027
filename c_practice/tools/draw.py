"""Генератор исходных SVG и PNG. Требуются cairosvg, Pillow и шрифты DejaVu только для пересоздания.
Готовые PNG/SVG включены в проект; для сборки C Python не нужен.
"""
from pathlib import Path
from html import escape
import cairosvg
ROOT = Path(__file__).resolve().parents[1] / 'assets'
W = 1280
INK='#142b40'; MUT='#526579'; BLUE='#1766ac'; TEAL='#067e76'; BG='#f7f9fc'; LINE='#cbd7e2'; PALE='#e8f2fd'; MINT='#e3f5ef'; GOLD='#fff1d2'; RED='#ad443b'
class Fig:
 def __init__(self,name,title,subtitle,h=500):
  self.name=name;self.h=h;self.s=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" viewBox="0 0 {W} {h}"><defs><marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10z" fill="context-stroke"/></marker></defs>']
  self.rect(0,0,W,h,BG,stroke='none',r=0);self.rect(0,0,12,h,TEAL,stroke='none',r=0)
  self.text(40,54,title,36,bold=True);self.text(40,88,subtitle,22,MUT)
 def rect(self,x,y,w,h,fill='white',stroke=LINE,r=12):self.s.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="2"/>')
 def text(self,x,y,t,size=24,color=INK,bold=False,center=False,mono=False):
  self.s.append(f'<text x="{x}" y="{y}" font-family="{("DejaVu Sans Mono" if mono else "DejaVu Sans")}" font-size="{size}" fill="{color}" font-weight="{700 if bold else 400}" text-anchor="{("middle" if center else "start")}">{escape(str(t))}</text>')
 def arrow(self,x,y,x2,y2,c=BLUE): self.s.append(f'<path d="M{x} {y} L{x2} {y2}" fill="none" stroke="{c}" stroke-width="3" marker-end="url(#arrow)"/>'); self.s.append(f'<circle cx="{x}" cy="{y}" r="3" fill="{c}"/>')
 def line(self,x,y,x2,y2,c=LINE):self.s.append(f'<path d="M{x} {y} L{x2} {y2}" stroke="{c}" stroke-width="2"/>')
 def box(self,x,y,w,h,title,sub='',fill=PALE,mono=False):
  self.rect(x,y,w,h,fill);self.text(x+w/2,y+(h/2 if sub else h/2+9),title,25,bold=True,center=True,mono=mono); 
  if sub:self.text(x+w/2,y+h/2+31,sub,19,MUT,center=True)
 def note(self,t,y=None):
  y=self.h-64 if y is None else y; self.rect(35,y,1210,43,MINT,stroke='none',r=8);self.text(52,y+29,t,21,TEAL,bold=True)
 def save(self):
  p=ROOT/(self.name+'.svg');p.write_text(''.join(self.s)+'</svg>');cairosvg.svg2png(url=str(p),write_to=str(p.with_suffix('.png')))

f=Fig('01_argv','Аргументы — это строки','Командная строка: ./build/01_args 12 -3 +5',480)
f.box(45,133,235,65,'argc = 4',mono=True)
for i,t in enumerate(['./build/01_args','12','-3','+5','NULL']):
 y=125+i*57;f.box(335,y,170,45,f'argv[{i}]',fill=PALE,mono=True)
 if i<4:
  f.arrow(505,y+22,648,y+22);f.box(650,y,510,45,'"'+t+'\\0"',fill=MINT,mono=True)
 else:f.text(665,y+30,'NULL — не строка',22,MUT)
f.text(45,246,'i = 1 ... argc − 1',23,BLUE,bold=True,mono=True);f.text(45,280,'argv[0] пропускаем',21,MUT)
f.note('argc — число аргументов, включая имя запуска; argv[argc] — NULL.');f.save()

f=Fig('02_parse','Преобразование строки в число','strtoimax(text, &end, 10): значение и позиция остановки',450)
for row,(s,val,end,desc,ok) in enumerate([('+12\\0','12',3,'Вся строка разобрана',True),('12x\\0','12',2,'Остался символ x',False),('2147483648\\0','2147483648',10,'Вне диапазона int32_t',False)]):
 y=125+row*83;f.box(40,y,310,64,s,fill=PALE,mono=True);f.arrow(350,y+32,430,y+32);f.box(432,y,280,64,val,fill=PALE,mono=True);f.text(750,y+28,desc,23,TEAL if ok else RED,bold=True);f.text(750,y+54,f'end = text + {end}',19,MUT,mono=True)
f.note('Проверяем синтаксис, errno, *end и диапазон перед приведением к int32_t.');f.save()

f=Fig('03_accumulators','Два накопителя — один проход','Пример: 12, −3, +5, −8. Ноль относится к чётным.',440)
cols=[['Старт','12','−3','+5','−8'],['0','12','12','12','4'],['0','0','−3','2','2']];xs=[250,455,660,865,1070]
for j,x in enumerate(xs):f.text(x,145,cols[0][j],25,center=True,bold=True)
for r,(lab,c) in enumerate([('even',TEAL),('odd',BLUE)]):
 y=175+r*90;f.text(40,y+40,lab,27,c,bold=True,mono=True)
 for j,x in enumerate(xs):f.box(x-72,y,144,63,cols[r+1][j],fill=MINT if r==0 else PALE,mono=True)
 if r==0: f.line(42,y+75,1230,y+75)
f.note('После каждого шага накопители содержат суммы уже обработанных аргументов.');f.save()

f=Fig('04_bit_ops','Бит: извлечь и установить','x = 13 = 00001101₂; нумерация справа налево, начиная с нуля.',520)
for row,(label,bits,focus) in enumerate([('x','00001101',2),('x >> 2','00000011',0),('(x >> 2) & 1u','00000001',0),('bit << 5','00100000',5)]):
 y=135+row*76;f.text(42,y+42,label,25,mono=True,bold=True)
 for i,b in enumerate(bits):
  k=7-i;x=600+i*76
  if row==0:f.text(x+32,y-8,str(k),18,MUT,center=True)
  f.rect(x,y,64,55,MINT if k==focus else 'white',TEAL if k==focus else LINE,6);f.text(x+32,y+37,b,28,TEAL if k==focus else INK,bold=True,center=True,mono=True)
f.note('Сдвиг вправо переносит нужный бит в позицию 0; & 1u убирает все остальные.');f.save()

f=Fig('05_mapping','Два направления таблицы перестановки','Нельзя путать: какой вход подключён к выходу и куда отправить вход.',450)
for y,title,values in [(132,'source[d] = s (семинар)',[2,0,1,3,4,5,6,7]),(265,'dest[s] = d (ДЗ)',[1,2,0,3,4,5,6,7])]:
 f.text(42,y+27,title,26,bold=True,mono=True)
 for i,v in enumerate(values):
  x=560+i*82;f.text(x+35,y-6,str(i),19,MUT,center=True);f.box(x,y,70,53,str(v),fill=MINT if i<3 else PALE,mono=True)
 f.text(42,y+64,'выход d ← вход s' if y==132 else 'вход s → выход d',22,TEAL)
f.note('Пример: входной бит 2 идёт в выход 0; source[0] = 2, dest[2] = 0.');f.save()

f=Fig('06_bit_trace','Собираем новый байт, не портя исходный','x = 5 (00000101); source = {2, 0, 1, 3, 4, 5, 6, 7}',480)
headers=['Шаг d','source[d]','Извлечён bit','bit << d','result после OR'];xs=[50,240,475,710,935];width=[175,220,220,210,295]
for x,w,t in zip(xs,width,headers):f.rect(x,122,w,50,PALE);f.text(x+w/2,154,t,20,bold=True,center=True)
for r,vals in enumerate([['0','2','1','00000001','00000001'],['1','0','1','00000010','00000011'],['2','1','0','00000000','00000011'],['3…7','3…7','0','00000000','00000011']]):
 y=181+r*53
 for x,w,t in zip(xs,width,vals):f.rect(x,y,w,45,MINT if x==935 else 'white');f.text(x+w/2,y+30,t,22,center=True,mono=True)
f.note('Результат 3. Каждый выходной бит записывается ровно один раз; остальные не меняются.');f.save()

f=Fig('07_words','Граница слова — любой байт вне a…z','Поток может содержать NUL, 0xFF, цифры и заглавные буквы.',445)
values=['a','b','e','c','!','g','r','e','e','n','FF','x','EOF'];xx=44
for i,v in enumerate(values):
 w=82 if v=='EOF' else 78; x=xx+i*91; f.box(x,155,w,65,v,fill=MINT if i in [0,1,2,3,5,6,7,8,9,11] else GOLD,mono=True)
for x1,x2,lab in [(44,395,'abec · длина 4'),(499,941,'green · длина 5'),(1045,1123,'x')]:
 f.line(x1,237,x1,256,TEAL);f.line(x1,256,x2,256,TEAL);f.line(x2,237,x2,256,TEAL);f.text((x1+x2)/2,287,lab,21,TEAL,center=True)
f.text(45,344,'abec: подходит',24,bold=True);f.text(450,344,'green: подходит',24,bold=True);f.text(940,344,'x: слишком короткое',22,MUT)
f.note('EOF завершает последнее слово, но не является байтом входного потока.');f.save()

f=Fig('08_state','Храним только две последние буквы','Обработка слова green. Сдвиг: previous = last; last = c; ++length.',500)
for i,(c,p,l,n) in enumerate([('g','—','g',1),('r','g','r',2),('e','r','e',3),('e','e','e',4),('n','e','n',5)]):
 x=43+i*244; f.rect(x,132,218,258,'white');f.text(x+109,165,'прочитали '+c,21,bold=True,center=True)
 f.text(x+109,199,'previous   last',17,MUT,mono=True,center=True);f.box(x+15,215,88,60,p,fill=PALE,mono=True);f.box(x+116,215,88,60,l,fill=MINT,mono=True);f.text(x+109,318,f'length = {n}',22,center=True,mono=True);f.text(x+109,357,'проверка позже',18,MUT,center=True)
 if i<4:f.arrow(x+219,245,x+242,245)
f.note('При разделителе / EOF: length ≥ 2 и previous == e → обновляем best.');f.save()

# Дополнительные схемы для визуального конспекта второй редакции.
f=Fig('14_bit_wiring','Перестановка: меняем места битов, а не их значения','Пример: source = {2, 0, 1, 3, 4, 5, 6, 7}; x = 5, ответ = 3.',510)
for i in range(8):
 k=7-i;x=300+i*115
 f.text(x+43,131,str(k),21,MUT,center=True)
 f.box(x,145,86,62,'1' if k in (0,2) else '0',fill=MINT if k in (0,2) else PALE,mono=True)
 f.box(x,330,86,62,'1' if k in (0,1) else '0',fill=MINT if k in (0,1) else PALE,mono=True)
 f.text(x+43,421,str(k),21,MUT,center=True)
f.text(42,172,'Вход: 5',27,bold=True);f.text(42,200,'00000101',23,mono=True)
f.text(42,356,'Выход: 3',27,bold=True);f.text(42,384,'00000011',23,mono=True)
for d,s in enumerate([2,0,1,3,4,5,6,7]):
 x1=343+(7-s)*115;x2=343+(7-d)*115
 f.arrow(x1,208,x2,328,TEAL if s in (0,2) else '#93a5b7')
f.note('source[0] = 2: выходной бит 0 получает значение входного бита 2.');f.save()

f=Fig('15_bit_cheatsheet','Побитовые операции: краткая шпаргалка','Для наглядности показаны младшие 4 бита unsigned; x = 12, y = 10.',565)
for i,(op,formula,res,desc) in enumerate([('&','1100 & 1010','1000','1, если оба бита равны 1'),('|','1100 | 1010','1110','1, если хотя бы один равен 1'),('^','1100 ^ 1010','0110','1, если биты различны'),('~','~1100','0011','Инверсия каждого бита'),('<<','1100 << 1','1000','Сдвиг влево, показаны 4 бита'),('>>','1100 >> 1','0110','Сдвиг вправо, слева нули')]):
 x=42+(i%2)*606;y=124+(i//2)*125
 f.rect(x,y,580,108,'white');f.text(x+20,y+35,op,29,BLUE,True,mono=True);f.text(x+105,y+35,formula+' → '+res,24,INK,True,mono=True);f.text(x+20,y+79,desc,22,MUT)
f.note('~ и << действуют на всю ширину unsigned; здесь отображены только 4 младших бита.');f.save()

f=Fig('16_getchar','getchar(): один вызов — один байт или EOF','stdin — стандартный поток ввода. Пример содержит обычные и бинарные данные.',540)
for i,(b,v) in enumerate([('A','65'),('NUL','0'),('0xFF','255'),('e','101')]):
 x=290+i*180;f.box(x,133,145,65,b,fill=PALE,mono=True);f.arrow(x+72,198,x+72,275);f.box(x,278,145,65,v,fill=MINT,mono=True)
f.text(42,172,'Байты stdin',25,bold=True);f.text(42,316,'Результат int',25,bold=True)
f.box(1010,133,205,65,'конец ввода',fill=GOLD);f.arrow(1112,198,1112,275);f.box(1010,278,205,65,'EOF (< 0)',fill=GOLD,mono=True)
f.text(42,235,'getchar()',25,BLUE,True,mono=True)
f.text(42,402,'int c; while ((c = getchar()) != EOF) { /* обработка */ }',25,BLUE,True,mono=True)
f.text(42,442,'После EOF: ferror(stdin) отличает ошибку чтения от конца потока.',23,MUT)
f.note('NUL и 255 — данные; EOF — специальное значение int, не байт.');f.save()

f=Fig('17_word_finish','Когда слово заканчивается?','Разделитель или чистый EOF: проверяем слово, затем сбрасываем только его состояние.',490)
f.box(45,133,345,96,'Текущее слово','green · length = 5',fill=PALE)
f.arrow(390,181,470,181);f.box(472,133,320,96,'previous == e?','length ≥ 2',fill=GOLD,mono=True)
f.arrow(792,181,870,181);f.box(872,133,360,96,'best = max(best, 5)','если условие выполнено',fill=MINT,mono=True)
f.box(45,290,345,81,'length = 0','previous = last = 0',fill=PALE,mono=True);f.box(472,290,760,81,'best сохраняется','следующее слово начинаем с нулевой длины',fill=MINT)
f.arrow(390,330,470,330);f.note('При EOF вызываем finish_word ещё раз: последний байт мог быть буквой.');f.save()

# Диаграммы задачи 4: проверяемая компоновка, единый формат 16:9.
from draw_task4 import generate
generate()
