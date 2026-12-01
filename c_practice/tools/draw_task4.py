"""Диаграммы задачи 4, единый формат 1280 × 720.
Текст размещается только в отведённых областях; ширина и высота проверяются
по метрикам шрифта. SVG и PNG генерируются из одного источника.
Для генерации: Pillow, CairoSVG, DejaVu Sans и DejaVu Sans Mono.
"""
from pathlib import Path
from html import escape
from functools import lru_cache
from PIL import ImageFont
import cairosvg

ROOT = Path(__file__).resolve().parents[1] / 'assets'
W, H = 1280, 720
INK, MUT, BLUE, TEAL = '#142b40', '#526579', '#1766ac', '#067e76'
BG, LINE, PALE, MINT, GOLD = '#f7f9fc', '#cbd7e2', '#e8f2fd', '#e3f5ef', '#fff1d2'
RED = '#a73b35'

@lru_cache(None)
def font(size, mono, bold):
    family = 'DejaVuSansMono' if mono else 'DejaVuSans'
    return ImageFont.truetype(f'{family}{"-Bold" if bold else ""}.ttf', size)

class Slide:
    def __init__(self, name, num, title, sub, footer):
        self.name = name
        self.ink = []
        self.arrows = []
        self.s = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" xml:space="preserve">']
        self.box(0,0,W,H,BG,stroke='none',r=0)
        self.box(0,0,10,H,TEAL,stroke='none',r=0)
        self.text(42,22,1196,27,f'ЗАДАЧА 4   /   {num:02d}',size=19,color=TEAL,bold=True)
        self.text(42,53,1196,56,title,size=40,bold=True)
        self.text(42,116,1196,44,sub,size=24,color=MUT,min_size=23)
        self.box(42,645,1196,51,MINT,stroke='none',r=10)
        self.text(60,650,1160,41,footer,size=23,min_size=21,color=TEAL,bold=True)
    def box(self,x,y,w,h,fill='white',stroke=LINE,r=12):
        assert 0 <= x and 0 <= y and x+w <= W and y+h <= H, (self.name,x,y,w,h)
        self.s.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="2"/>')
    def text(self,x,y,w,h,lines,size=28,color=INK,bold=False,mono=False,align='left',min_size=None):
        if isinstance(lines,str): lines=lines.split('\n')
        if min_size is None: min_size=size
        # All lines must fit the designated rectangle, including font ascent/descent.
        for sz in range(size,min_size-1,-1):
            ft=font(sz,mono,bold); ascent,desc=ft.getmetrics(); step=ascent+desc+5
            widths=[ft.getlength(t) for t in lines]
            total=(len(lines)-1)*step+ascent+desc
            if max(widths, default=0)+4<=w and total<=h: break
        else: raise ValueError(f'{self.name}: {lines!r} does not fit {w}×{h} (min {min_size})')
        assert x>=0 and y>=0 and x+w<=W and y+h<=H
        base=y+(h-total)/2+ascent
        tx=x+w/2 if align=='center' else x
        fam='DejaVu Sans Mono' if mono else 'DejaVu Sans'
        for i,t in enumerate(lines):
            # Bounding box of visible glyphs, positioned on the actual baseline.
            left,top,right,bottom=ft.getbbox(t,anchor='ls')
            start=tx-widths[i]/2 if align=='center' else tx
            baseline=base+i*step
            ink=(start+left,baseline+top,start+right,baseline+bottom,t)
            if t.strip(): self.ink.append(ink)
            self.s.append(f'<text x="{tx}" y="{base+i*step}" font-family="{fam}" font-size="{sz}" font-weight="{700 if bold else 400}" fill="{color}" text-anchor="{"middle" if align=="center" else "start"}">{escape(t)}</text>')
    def card(self,x,y,w,h,head,body=None,fill='white',mono=False,hs=28,bs=23):
        self.box(x,y,w,h,fill)
        if body is None:
            self.text(x+14,y+8,w-28,h-16,head,size=hs,bold=True,mono=mono,align='center',min_size=hs-2)
        else:
            self.text(x+14,y+8,w-28,42,head,size=hs,bold=True,mono=mono,align='center',min_size=hs-2)
            self.text(x+14,y+58,w-28,h-66,body,size=bs,color=MUT,align='center',min_size=bs-2)
    def arrow(self,x,y,x2,y2,c=BLUE):
        import math
        dx=x2-x;dy=y2-y;n=math.hypot(dx,dy);ux=dx/n;uy=dy/n
        self.arrows.append((x,y,x2,y2))
        bx=x2-13*ux;by=y2-13*uy
        self.s.append(f'<path d="M{x} {y} L{bx} {by}" fill="none" stroke="{c}" stroke-width="3.5"/>')
        self.s.append(f'<path d="M{x2} {y2} L{bx-6*uy} {by+6*ux} L{bx+6*uy} {by-6*ux} Z" fill="{c}"/>')
    def save(self):
        # Check for intersections of glyph bounds, and for arrows crossing text.
        for i,(l,t,r,b,label) in enumerate(self.ink):
            assert 0<=l<=r<=W and 0<=t<=b<=H, (self.name,label,'out of bounds')
            for L,T,R,B,other in self.ink[i+1:]:
                assert not (l<R+2 and r>L-2 and t<B+2 and b>T-2), (self.name,label,other,'text overlap')
            for x1,y1,x2,y2 in self.arrows:
                # These slides only use horizontal and vertical arrows.
                assert x1==x2 or y1==y2
                assert not (min(x1,x2)-6<r and max(x1,x2)+6>l and min(y1,y2)-6<b and max(y1,y2)+6>t), (self.name,label,'arrow overlap')
        svg=ROOT/(self.name+'.svg'); svg.write_text(''.join(self.s)+'</svg>',encoding='utf-8')
        cairosvg.svg2png(url=str(svg),write_to=str(svg.with_suffix('.png')))

JOBS=[('report','94','0x7000'),('fix','1097','0x7120'),('backup','94','0x7240'),('alert','1095','0x7360'),('log','97','0x7480')]
ORDER=[1,3,4,2,0]
COLORS=[PALE,MINT,PALE,MINT,PALE]

def generate():
    # 01: полная постановка задачи, все пять элементов из программы.
    s=Slide('19_jobs_big_picture',1,'Что нужно получить?','Сначала больший приоритет, при равенстве — название по возрастанию.','Сортируем очередь из пяти указателей. Сами заявки остаются на своих адресах.')
    for y,inds,label in [(200,range(5),'ДО СОРТИРОВКИ'),(440,ORDER,'ПОСЛЕ СОРТИРОВКИ')]:
        s.text(42,y-39,1196,33,label,size=23,color=BLUE,bold=True)
        for i,k in enumerate(inds):
            name,pr,_=JOBS[k];x=42+i*242
            s.card(x,y,228,116,name,f'приоритет {pr}',COLORS[k],mono=True,hs=30,bs=23)
    s.arrow(640,333,640,386,TEAL)
    s.text(675,339,500,40,'qsort + компаратор',size=27,mono=True,color=TEAL,bold=True)
    s.save()

    # 02: сигнатура apply и её тело.
    s=Slide('09_callback',2,'Указатель на функцию: сигнатура apply','Сначала — простой пример без структур: функция получает другую функцию как параметр.','operation — это указатель на функцию int -> int; в теле apply вызов идёт через operation(x).')
    s.box(42,180,1196,175,PALE)
    s.text(66,194,1148,147,['static int apply(int x, int (*operation)(int))','{','    return operation(x);','}'],size=29,mono=True,min_size=28)
    s.text(42,381,1196,34,'Как читать сигнатуру',size=24,color=BLUE,bold=True)
    s.box(42,423,364,144,'white')
    s.text(58,437,332,38,'int x',size=29,mono=True,bold=True,align='center')
    s.text(58,484,332,61,'обычный аргумент: x',size=20,color=MUT,align='center',min_size=18)
    s.box(458,423,364,144,'white')
    s.text(474,437,332,38,'int (*operation)(int)',size=24,mono=True,bold=True,align='center')
    s.text(474,484,332,61,'указатель на функцию int -> int',size=20,color=MUT,align='center',min_size=18)
    s.box(874,423,364,144,'white')
    s.text(890,437,332,38,'return operation(x);',size=26,mono=True,bold=True,align='center')
    s.text(890,484,332,61,'apply вызывает operation(x)',size=20,color=MUT,align='center',min_size=18)
    s.save()

    # 03: применение callback к структуре.
    s=Slide('20_priority_call',3,'У каждой заявки — своё правило','Поле priority содержит адрес функции, а не число приоритета.','a->priority(a) берёт функцию из заявки и передаёт ей адрес этой же заявки.')
    for y,title,fn,calc,num in [(190,'fix','urgent_priority','1000 + (100 − 3)','1097'),(416,'report','normal_priority','100 − 6','94')]:
        s.box(42,y,365,174,PALE)
        s.text(58,y+10,333,42,f'title = "{title}"',size=27,mono=True,bold=True,align='center')
        s.text(58,y+63,333,34,'priority →',size=24,color=BLUE,mono=True,align='center')
        s.text(58,y+104,333,48,fn,size=24,mono=True,bold=True,align='center')
        s.arrow(420,y+87,482,y+87)
        s.card(495,y,422,174,f'{fn}(a)', ['вычисляем по названию',calc],MINT,mono=True,hs=23,bs=25)
        s.arrow(930,y+87,988,y+87,TEAL)
        s.card(1001,y,237,174,num,'приоритет',GOLD,mono=True,hs=35,bs=25)
    s.save()

    # 04: Flexible array member: показываем реальный смысл расположения в памяти.
    s=Slide('10_flexible',4,'Почему title[] лежит внутри объекта','Байты title идут в том же блоке памяти сразу после фиксированной части объекта.','j указывает на начало блока; j->title — на первый символ строки внутри того же блока.')
    s.box(42,170,1196,165,'white')
    s.text(62,182,1156,140,['struct job {','    int (*priority)(const struct job *);','    char title[];','};'],size=24,mono=True,min_size=22)
    s.box(42,352,1196,64,PALE)
    s.text(58,362,1164,44,'struct job *j = malloc(sizeof(*j) + len + 1);',size=29,mono=True,bold=True,align='center')
    s.text(42,438,1196,32,'Один выделенный блок памяти',size=24,color=BLUE,bold=True)
    s.box(42,474,1196,106,'white',stroke=BLUE,r=8)
    # segments
    s.box(42,474,470,106,PALE,stroke=BLUE,r=8)
    s.text(54,483,446,36,'фиксированная часть struct job',size=22,bold=True,align='center',min_size=20)
    s.text(54,522,446,48,'поле priority: адрес функции',size=20,color=MUT,align='center')
    s.box(512,474,130,106,'#eef1f4',stroke=LINE,r=0)
    s.text(520,486,114,32,'padding',size=22,bold=True,align='center',color=MUT)
    # padding description omitted for compactness
    for i,c in enumerate(['f','i','x','\\0']):
        x=642+i*106
        s.box(x,474,106,106,MINT,stroke=TEAL,r=0)
        s.text(x+8,486,90,32,f't[{i}]',size=18,mono=True,bold=True,align='center')
        s.text(x+8,527,90,38,c,size=30,mono=True,bold=True,align='center')
    s.box(1066,474,172,106,'#eef1f4',stroke=LINE,r=0)
    s.text(1078,499,148,48,'title закончен',size=19,color=MUT,align='center')
    # pointers
    s.arrow(144,618,144,582,BLUE)
    s.text(42,614,78,30,'j',size=24,mono=True,bold=True,align='center',color=BLUE)
    s.arrow(854,618,854,582,TEAL)
    s.text(930,614,250,30,'j->title',size=24,mono=True,bold=True,align='center',color=TEAL)
    s.save()

    # 05: явное различие адреса ячейки и значения в ней.
    s=Slide('21_jobs_array_layout',5,'Массив указателей — не массив объектов','Первые три заявки из примера. Адреса условные (указатель занимает 8 байт).','jobs[i] — значение указателя; &jobs[i] — адрес ячейки с этим значением.')
    for i in range(3):
        name,pr,addr=JOBS[i];x=42+i*404;slot=hex(0x4010+i*8)
        s.text(x,186,388,36,f'&jobs[{i}] = {slot}',size=25,mono=True,color=BLUE,bold=True,align='center')
        s.box(x,238,388,111,PALE)
        s.text(x+10,246,368,38,f'jobs[{i}]',size=24,mono=True,align='center')
        s.text(x+10,290,368,49,addr,size=33,mono=True,bold=True,align='center')
        s.arrow(x+194,361,x+194,433,TEAL)
        s.box(x,446,388,141,MINT)
        s.text(x+12,455,364,42,f'job @ {addr}',size=27,mono=True,bold=True,align='center')
        s.text(x+12,505,364,65,[f'title = "{name}"',f'приоритет = {pr}'],size=23,align='center')
    s.save()

    # 06: сигнатуры qsort и comparator.
    s=Slide('22_signatures',6,'Сигнатуры qsort и compare_jobs','Сначала смотрим на точные объявления: что принимает qsort и какую функцию ждёт compar.','compar в qsort обязан иметь тип int (*)(const void *, const void *).',)
    s.box(42,180,1196,160,PALE)
    s.text(60,194,1160,132,['void qsort(void *base, size_t nmemb, size_t size,','           int (*compar)(const void *, const void *));'],size=28,mono=True,min_size=27)
    s.box(42,378,1196,120,'white')
    s.text(60,392,1160,92,['static int compare_jobs(const void *lhs,','                        const void *rhs);'],size=29,mono=True,min_size=28)
    s.box(42,534,365,78,MINT)
    s.text(58,546,333,52,['base = jobs', 'nmemb = count'],size=20,bold=True,align='center',min_size=18)
    s.box(458,534,365,78,MINT)
    s.text(474,546,333,52,['size = sizeof(jobs[0])', 'размер указателя'],size=21,bold=True,align='center',min_size=19)
    s.box(874,534,364,78,MINT)
    s.text(890,546,332,52,['compar = compare_jobs', 'наша функция сравнения'],size=21,bold=True,align='center',min_size=19)
    s.save()

    # 07: разбор вызова qsort и его аргументов.
    s=Slide('22_qsort_call',7,'Как читать вызов qsort','Теперь связываем аргументы qsort с нашим массивом jobs[].','Частая ошибка: sizeof(struct job) вместо sizeof(jobs[0]).')
    s.box(42,180,1196,91,PALE)
    s.text(59,192,1162,66,'qsort(jobs, count, sizeof(jobs[0]), compare_jobs);',size=30,mono=True,bold=True,align='center',min_size=28)
    args=[('jobs','адрес начала массива','массив из указателей на job'),('count','число элементов','сколько ячеек сортировать'),('sizeof(jobs[0])','размер одной ячейки','размер struct job *'),('compare_jobs','функция сравнения','получает lhs и rhs как const void *')]
    for i,(code,a,b) in enumerate(args):
        x=42+(i%2)*606;y=304+(i//2)*151
        s.box(x,y,590,133,MINT if i==2 else 'white')
        s.text(x+18,y+10,554,39,code,size=29,mono=True,bold=True,color=BLUE)
        s.text(x+18,y+55,554,67,[a,b],size=24,color=MUT)
    s.save()

    # 07: одинаковый принцип для int и массива указателей.
    s=Slide('11_qsort',8,'Что получает компаратор?','qsort передаёт адрес элемента массива. Тип элемента определяет тип адреса.','Для jobs[] компаратор получает адрес ячейки массива, а не сразу адрес объекта.')
    for y,arr,elem,ptr in [(196,'int values[]','int','const int *'),(418,'struct job *jobs[]','struct job *','struct job *const *')]:
        s.text(42,y-40,1196,35,arr,size=26,mono=True,bold=True,color=BLUE)
        s.card(42,y,275,133,'lhs','const void *',PALE,mono=True,hs=30)
        s.arrow(330,y+67,390,y+67)
        s.card(403,y,384,133,elem,'тип ячейки массива',MINT,mono=True,hs=26)
        s.arrow(800,y+67,860,y+67)
        s.card(873,y,365,133,ptr,'тип после приведения',GOLD,mono=True,hs=24)
    s.save()

    # 08: от адреса ячейки к адресу объекта — пошагово.
    s=Slide('13_indirection',9,'Два уровня косвенности','Пример: qsort передал в lhs адрес второй ячейки массива (&jobs[1]).','Сначала читаем адрес заявки из ячейки, потом обращаемся к её полям.')
    for x,w,head,body,fill in [(42,344,'lhs = 0x4018','const void *',PALE),(468,344,'jobs[1] = 0x7120','struct job *',MINT),(894,344,'job @ 0x7120','title = "fix"',GOLD)]:
        s.card(x,185,w,122,head,body,fill,mono=True,hs=26)
    s.arrow(399,246,455,246);s.arrow(825,246,881,246,TEAL)
    for i,(code,desc) in enumerate([('struct job *const *cell = lhs;','Восстановили тип адреса ячейки.'),('const struct job *a = *cell;','Прочитали значение из ячейки.'),('int pa = a->priority(a);','Вызвали функцию заявки: 1097.')]):
        y=339+i*91;s.box(42,y,1196,76,'white')
        s.text(60,y+7,688,62,code,size=27,mono=True,color=BLUE,bold=True,min_size=26)
        s.text(770,y+7,450,62,desc,size=23,color=MUT,min_size=21)
    s.save()

    # 09: 4 шага компаратора, не смешиваем псевдокод и C.
    s=Slide('23_comparator_steps',10,'Компаратор: четыре шага','Полная логика compare_jobs: от const void * до возвращаемого знака.','Компаратор только сравнивает. Перестановку элементов делает qsort.')
    cards=[('1. Восстановить тип ячеек',['struct job *const *ca = lhs;','struct job *const *cb = rhs;']),('2. Получить адреса заявок',['const struct job *a = *ca;','const struct job *b = *cb;']),('3. Вычислить приоритеты',['int pa = a->priority(a);','int pb = b->priority(b);']),('4. Вернуть знак',['if (pa != pb)','    return (pa < pb) - (pa > pb);','return strcmp(a->title, b->title);'])]
    for i,(title,code) in enumerate(cards):
        x=42+(i%2)*606;y=184+(i//2)*221
        s.box(x,y,590,200,PALE if i in (0,3) else 'white')
        s.text(x+18,y+12,554,40,title,size=27,color=BLUE,bold=True)
        s.text(x+18,y+62,554,119,code,size=24,mono=True,min_size=23)
    s.save()

    # 10: три случая, реальные ранги и вторичный критерий.
    s=Slide('18_compare',11,'Какой знак возвращать?','Сортируем по убыванию приоритета; при равенстве — по возрастанию названия.','Не используем pb - pa: разность произвольных int может переполниться.')
    for i,(a,b,cond,result,explain) in enumerate([('fix: 1097','report: 94','pa > pb','−1','fix раньше report'),('report: 94','fix: 1097','pa < pb','+1','report позже fix'),('backup: 94','report: 94','pa == pb','strcmp < 0','backup раньше report')]):
        x=42+i*404;s.box(x,182,388,367,'white')
        s.text(x+16,195,356,83,[a,b],size=27,mono=True,bold=True,align='center')
        s.box(x+20,294,348,54,PALE)
        s.text(x+25,299,338,44,cond,size=26,mono=True,align='center')
        s.box(x+20,365,348,84,GOLD if i==2 else MINT)
        s.text(x+25,373,338,68,result,size=34,mono=True,bold=True,align='center')
        s.text(x+14,468,360,66,explain,size=24,bold=True,align='center',min_size=22)
    s.text(42,568,1196,48,'0 означает эквивалентность по всем критериям.',size=25,color=MUT,align='center')
    s.save()

    # 11: показать адреса в массиве до и после, все 5 объектов.
    s=Slide('12_sort',12,'Меняются значения в ячейках','Одна и та же заявка всегда находится по тому же адресу (условная память).','Адрес объекта не меняется: меняется только позиция этого адреса в jobs[].')
    for y,inds,label in [(213,range(5),'ДО: jobs[]'),(443,ORDER,'ПОСЛЕ: jobs[]')]:
        s.text(42,y-43,1196,36,label,size=25,mono=True,bold=True,color=BLUE)
        for i,k in enumerate(inds):
            name,pr,addr=JOBS[k];x=42+i*242
            s.text(x,y-5,228,28,f'[{i}]',size=21,mono=True,color=MUT,align='center')
            s.box(x,y+30,228,111,COLORS[k])
            s.text(x+8,y+39,212,42,addr,size=29,mono=True,bold=True,align='center')
            s.text(x+8,y+86,212,43,f'→ {name}',size=24,mono=True,align='center')
    s.arrow(640,364,640,410,TEAL)
    s.save()

    # 12: общий алгоритм (порядок реального кода).
    s=Slide('24_jobs_solution_flow',13,'Весь путь решения','От создания очереди до освобождения каждого объекта.', 'При ошибке переходим в cleanup; free(NULL) допустим.')
    steps=[('Создать заявки','job_create(title, priority)'),('Проверить аллокации','если jobs[i] == NULL → cleanup'),('Вызвать сортировку','qsort(jobs, count, sizeof(jobs[0]), compare_jobs)'),('Вывести результат','jobs[i]->priority(jobs[i]), jobs[i]->title'),('Освободить заявки','free(jobs[i])')]
    for i,(title,code) in enumerate(steps):
        y=179+i*91
        s.box(42,y,62,70,PALE,stroke='none')
        s.text(48,y+5,50,60,str(i+1),size=30,bold=True,color=BLUE,align='center')
        s.box(120,y,1118,70,'white')
        s.text(138,y+6,340,58,title,size=25,bold=True,min_size=24)
        s.text(493,y+6,727,58,code,size=23,mono=True,color=BLUE,min_size=22)
        if i<4:s.arrow(73,y+72,73,y+88,TEAL)
    s.save()

if __name__ == '__main__':
    generate()
