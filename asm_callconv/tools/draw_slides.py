"""Векторные слайды 16:9. Python 3 + reportlab, системные DejaVu Sans.
Запуск из любого каталога: python3 tools/draw_slides.py.
Слайды не требуют этих зависимостей для просмотра.
"""
from pathlib import Path
from reportlab.pdfgen import canvas
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor
import math

ROOT=Path(__file__).resolve().parents[1]
FONT=Path('/usr/share/fonts/truetype/dejavu')
for name, filename in [('Body','DejaVuSans.ttf'),('Bold','DejaVuSans-Bold.ttf'),('Mono','DejaVuSansMono.ttf'),('Comment','DejaVuSans-Oblique.ttf')]:
    pdfmetrics.registerFont(TTFont(name,str(FONT/filename)))
W,H=1280,720
BG='#F7F9F8'; INK='#203449'; MUT='#465D6D'; BLUE='#295C7A'; TEAL='#216959'; PALE='#E4EEF5'; MINT='#E3F1E9'; GOLD='#F6ECD7'; RED='#8A413D'; WHITE='#FFFFFF'; LINE='#CBD8DC'; DARK='#EAF0F4'; CODE='#203449'; CYAN='#216959'; COMMENT='#476958'; ACCENT='#216959'
c=canvas.Canvas(str(ROOT/'slides/visual-notes.pdf'),pagesize=(W,H))
c.setTitle('АКОС • Ассемблер x86-64 • семинар 06')
page=0; titles=[]

def color(s):return HexColor(s)
def rect(x,y,w,h,fill=WHITE,stroke=None,r=0):
    assert 0<=x and 0<=y and x+w<=W and y+h<=H,(page,x,y,w,h)
    c.setFillColor(color(fill));c.setStrokeColor(color(stroke or fill));c.setLineWidth(1.5)
    (c.roundRect(x,H-y-h,w,h,r,fill=1,stroke=int(stroke is not None)) if r else c.rect(x,H-y-h,w,h,fill=1,stroke=int(stroke is not None)))
def txt(x,y,w,h,text,size=28,font='Body',fill=INK,align='left'):
    lines=text.split('\n') if isinstance(text,str) else text
    original=size
    while True:
        widths=[pdfmetrics.stringWidth(t,font,size) for t in lines]
        step=size*1.35; total=step*(len(lines)-1)+size*1.12
        if max(widths,default=0)<=w+0.1 and total<=h+0.1: break
        size-=1
        if size<18: break
    if size<original: print(f'fit slide {page}: {original}->{size}: {str(text)[:60]}')
    assert max(widths,default=0)<=w+0.1 and total<=h+0.1,(page,text,w,h,size,max(widths,default=0),total)
    assert 0<=x and 0<=y and x+w<=W and y+h<=H,(page,x,y,w,h)
    c.setFont(font,size);c.setFillColor(color(fill))
    base=y+(h-total)/2+size*.87
    for i,t in enumerate(lines):
        xx=x if align=='left' else x+w/2 if align=='center' else x+w
        (c.drawString if align=='left' else c.drawCentredString if align=='center' else c.drawRightString)(xx,H-base-i*step,t)
def arrow(x,y,x2,y2,fill=TEAL):
    c.setStrokeColor(color(fill));c.setFillColor(color(fill));c.setLineWidth(3.2)
    dx=x2-x;dy=y2-y;n=math.hypot(dx,dy);ux=dx/n;uy=dy/n;bx=x2-13*ux;by=y2-13*uy
    c.line(x,H-y,bx,H-by);p=c.beginPath();p.moveTo(x2,H-y2);p.lineTo(bx-6*uy,H-(by+6*ux));p.lineTo(bx+6*uy,H-(by-6*ux));p.close();c.drawPath(p,fill=1,stroke=0)
def route(points,fill=TEAL,bidir=False):
    # Draw a routed connection with arrowheads only at the actual endpoints.
    c.setStrokeColor(color(fill));c.setFillColor(color(fill));c.setLineWidth(3.2)
    path=c.beginPath();path.moveTo(points[0][0],H-points[0][1])
    for x,y in points[1:]: path.lineTo(x,H-y)
    c.drawPath(path,stroke=1,fill=0)
    def head(a,b):
        x,y=b;dx=x-a[0];dy=y-a[1];n=math.hypot(dx,dy);ux=dx/n;uy=dy/n
        bx=x-12*ux;by=y-12*uy
        p=c.beginPath();p.moveTo(x,H-y);p.lineTo(bx-5.5*uy,H-(by+5.5*ux));p.lineTo(bx+5.5*uy,H-(by-5.5*ux));p.close();c.drawPath(p,fill=1,stroke=0)
    head(points[-2],points[-1])
    if bidir:head(points[1],points[0])
def start(section,title,sub,foot):
    global page
    page+=1;titles.append((page,section,title));c.setFillColor(color(BG));c.rect(0,0,W,H,fill=1,stroke=0)
    rect(0,0,W,7,TEAL); rect(42,20,45,5,ACCENT)
    txt(100,10,1138,31,'АКОС / 06     '+section,18,'Bold',ACCENT)
    txt(42,47,1196,67,title,44,'Bold')
    txt(42,119,1196,46,sub,23,'Body',MUT)
    rect(42,170,1196,1,LINE)
    rect(34,640,1212,66,MINT,r=10)
    txt(42,650,1114,47,foot,22,'Bold',INK)
    txt(1182,650,56,41,f'{page:02}',23,'Mono',ACCENT,'right')
def end():c.showPage()
def card(x,y,w,h,title,body,fill=WHITE,ts=28,bs=25):
    # Editorial panels: unrounded, thin top rule, restrained semantic tint.
    rect(x,y,w,h,fill,LINE,r=12)
    rect(x+18,y+12,42,4,TEAL if fill==MINT else '#AB8746' if fill==GOLD else BLUE)
    txt(x+20,y+21,w-40,39,title,ts,'Bold',INK)
    txt(x+20,y+65,w-40,h-78,body,bs,'Body')
def code(x,y,w,h,lines,size=27):
    rect(x,y,w,h,DARK,LINE,r=10)
    rect(x+1,y+12,4,h-24,BLUE)
    # Comments are rendered with a separate italic font and softer colour.
    step=size*1.35;total=(len(lines)-1)*step+size*1.12
    assert total<=h-30,(page,lines,h,total)
    yy=y+(h-total)/2
    for i,line in enumerate(lines):
        f='Comment' if line.lstrip().startswith(('#','//')) else 'Mono'
        txt(x+22,yy+i*step,w-44,size*1.12,line,size,f,COMMENT if f=='Comment' else CODE)
def annotated(x,y,w,h,rows,size=25,code_width=565):
    # Each nonempty code line has its own explanatory comment.
    rect(x,y,w,h,DARK,LINE,r=10)
    rect(x+1,y+12,4,h-24,BLUE)
    if rows and isinstance(rows[0],str):
        rows=[(line, asm_comment(line)) for line in rows]
    step=(h-24)/len(rows)
    assert step>=size*1.12,(page,step,size)
    rect(x+code_width,y+10,1,h-20,LINE)
    for i,(line,comment) in enumerate(rows):
        yy=y+12+i*step
        txt(x+18,yy,code_width-32,step,line,size,'Mono',CODE)
        txt(x+code_width+14,yy,w-code_width-30,step,comment,size-1,'Comment',COMMENT)

def pill(x,y,w,h,s,fill=PALE,sz=28):
    rect(x,y,w,h,fill,LINE,9);txt(x+8,y+5,w-16,h-10,s,sz,'Mono',INK,'center')
def table(x,y,widths,rows,rowh=62,size=25,mono_cols=()):
    for i,row in enumerate(rows):
        xx=x
        for j,(w,t) in enumerate(zip(widths,row)):
            rect(xx,y+i*rowh,w-3,rowh-3,PALE if i==0 else (WHITE if i%2 else '#EEF3F4'))
            rect(xx,y+(i+1)*rowh-3,w-3,1,LINE)
            txt(xx+10,y+i*rowh+5,w-23,rowh-13,t,size,'Bold' if i==0 else 'Mono' if j in mono_cols else 'Body',BLUE if i==0 else INK,'center')
            xx+=w

def three(items,y=206,h=330):
    for i,(a,b,f) in enumerate(items):card(42+i*404,y,388,h,a,b,f)
def split(code_lines, title, body, size=28):
    code(42,188,650,412,code_lines,size)
    card(718,188,520,412,title,body,MINT,28,25)

# All addresses in illustrations are schematic; memory grows downward on the page.
def stack(x,y,w,rows,rh=57):
    # row: (address, content, fill); low addresses at top.
    for i,(addr,value,fill) in enumerate(rows):
        yy=y+i*rh
        txt(x,yy,w*.34-15,rh,addr,24,'Mono',MUT,'right')
        rect(x+w*.34,yy,w*.66,rh-3,fill,LINE,r=5)
        txt(x+w*.34+10,yy+3,w*.66-20,rh-9,value,25,'Mono',INK,'center')
def label(x,y,w,s):txt(x,y,w,36,s,24,'Bold',BLUE)
def note(x,y,w,h,s):card(x,y,w,h,'Важно',s,GOLD,26,23)
def lines(s):return s.strip('\n').splitlines()
def program(section,title,sub,foot,s,size=25):
    start(section,title,sub,foot)
    rows=lines(s)
    comments=[asm_comment(line) if line.strip()!='add rsp, 16' else ('Убрать неудачный слот' if 'Часть 2/4' in sub else 'Убрать напечатанный слот') for line in rows]
    annotated(42,186,1196,434,list(zip(rows,comments)),size,570);end()
def asm_comment(line):
    s=line.strip()
    common={
        '.intel_syntax noprefix':'Intel-синтаксис без % у регистров',
        '.text':'Секция машинного кода', '.global calculate':'Имя доступно линкеру из C',
        '.global process':'Имя доступно линкеру из C', 'calculate:':'Точка входа в calculate',
        'process:':'Точка входа в process', 'push rbp':'Сохранить старый rbp (8 байтов)',
        'mov rbp, rsp':'Зафиксировать базу кадра', 'mov rsp, rbp':'Вернуть rsp к базе кадра',
        'pop rbp':'Восстановить rbp вызывающей', 'ret':'Вернуться по адресу со стека',
        'mov r10, qword ptr [rbp + 16]':'Прочитать x (7-й аргумент)',
        'mov r11, qword ptr [rbp + 24]':'Прочитать y (8-й аргумент)',
        'mov r10, [rbp+16]':'Прочитать x', 'mov r11, [rbp+24]':'Прочитать y',
        'add r11, 1':'Вычислить y + 1', 'imul r10, r11':'Вычислить x * (y + 1)',
        'mov rax, rdi':'Начать сумму: rax = a', 'add rax, rsi':'Прибавить b',
        'add rax, rdx':'Прибавить c', 'add rax, rcx':'Прибавить d',
        'add rax, r8':'Прибавить e', 'add rax, r9':'Прибавить f',
        'add rax, r10':'Прибавить произведение к сумме',
        '.section .rodata':'Секция неизменяемых данных',
        '.Lin:  .asciz "%d"':'Формат ввода с завершающим NUL',
        '.Lout: .asciz "%d\\n"':'Формат вывода с LF и NUL',
        '.Lin:':'Метка формата ввода', '.Lout:':'Метка формата вывода',
        '.asciz "%d"':'Строка ввода + NUL', '.asciz "%d\\n"':'Строка вывода + LF + NUL',
        'push r12':'Сохранить исходный r12', 'sub rsp, 8':'Компенсировать push r12: rsp % 16 = 0',
        'xor r12d, r12d':'Обнулить счётчик элементов', '.Lread:':'Начало цикла чтения',
        'sub rsp, 16':'Выделить 16 байтов под слот',
        'lea rdi, [rip + .Lin]':'Арг. 1: адрес формата ввода',
        'mov rsi, rsp':'Арг. 2: адрес нового int',
        'xor eax, eax':'AL = 0: нет XMM-аргументов',
        'call scanf':'Прочитать int; результат в eax',
        'cmp eax, 1':'Установить флаги: eax - 1',
        'jne .Linput_done':'Если eax != 1, закончить ввод',
        'inc r12':'Учесть прочитанное число', 'jmp .Lread':'Повторить чтение',
        '.Linput_done:':'Ввод завершён', '.Lprint:':'Начало цикла вывода',
        'test r12, r12':'Проверить, остались ли числа', 'jz .Ldone':'Если r12 = 0, завершить',
        'lea rdi, [rip + .Lout]':'Арг. 1: адрес формата вывода',
        'mov esi, dword ptr [rsp]':'Арг. 2: значение последнего int',
        'call printf':'Напечатать число и перевод строки',
        'dec r12':'Уменьшить число оставшихся', 'jmp .Lprint':'Повторить вывод',
        '.Ldone:':'Общий выход из функции', 'add rsp, 8':'Убрать промежуток выравнивания',
        'pop r12':'Восстановить исходный r12',
        '// main.c':'Отдельный исходный файл на C', 'void process(void);':'Объявление функции из ASM', 'int main(void)':'Точка входа на C',
        '{':'Начало тела функции', '}':'Конец тела функции',
        'process();':'Вызвать ассемблерную функцию', 'return 0;':'Успешное завершение main',
    }
    if not s: return ''
    return common[s]

I='Введение / теория'; A='Задача 1 / calculate.S'; B='Задача 2 / process.S'
start('Повторение / семинар 05','Как CPU выбирает следующую инструкцию?','Условные переходы читают флаги из RFLAGS. Эти флаги заранее устанавливают cmp, test, add, sub и другие инструкции.','cmp и test готовят условие; jmp/jcc по нему выбирают следующий RIP.')
for i,(a,b) in enumerate([('ZF','результат = 0'),('SF','старший бит результата'),('CF','перенос / заём'),('OF','знаковое переполнение')]):
    x=42+i*302
    rect(x,183,290,78,PALE,LINE,r=8);txt(x+8,190,274,31,a,27,'Bold',BLUE,'center');txt(x+8,221,274,34,b,20,'Body',INK,'center')
card(42,286,580,160,'Кто выставляет флаги?',['cmp / test / add / sub / dec / inc и др.'],PALE,28,24)
card(658,286,580,160,'Кто читает флаги?',['jz / jnz / jge / jle / jc / cmovcc / setcc'],MINT,28,24)
card(42,470,580,108,'Безусловный переход',['jmp label  → перейти всегда'],GOLD,25,24)
card(658,470,580,108,'Условный переход',['jcc label  →  перейти, если условие по флагам истинно'],GOLD,25,22)
txt(42,595,1196,34,'Идея блока: сначала инструкция выставляет флаги, затем переход решает, куда пойдёт выполнение.',23,'Body',MUT,'center')
end()

start('Повторение / семинар 05','Инструкция cmp: сравнение через вычитание','cmp DST, SRC логически вычисляет DST − SRC, обновляет флаги, но не записывает результат обратно в операнды.','Обычно сразу после cmp идёт jcc:\nпереход лишь читает уже выставленные флаги.')
rect(42,188,1196,76,MINT,LINE,r=10)
txt(57,201,1166,48,'cmp eax, 0      # сравнить x с нулём: флаги как после eax - 0',28,'Mono',CODE,'center')
label(42,286,575,'Как выглядит условие if (x < 0) x = 0;')
annotated(42,324,575,216,[('cmp eax, 0','флаги от x - 0'),('jge .Lend','x >= 0: пропуск'),('mov eax, 0','иначе x = 0'),('.Lend:','продолжение')],22,260)
rect(655,324,583,90,MINT,LINE,r=12)
rect(673,336,42,4,TEAL)
txt(675,345,543,28,'Как читать cmp a, b',25,'Bold',INK)
txt(675,375,543,26,'Представь флаги после a - b',21,'Body',INK,'center')
table(655,430,[210,170,194],[['Переход','Проверка','Смысл'],['je / jz','ZF = 1','равно'],['jne / jnz','ZF = 0','не равно'],['jge','SF = OF','>=  (знаковое)'],['jle','ZF = 1 или\nSF ≠ OF','<=  (знаковое)']],58,20,(0,))
end()

start('Повторение / семинар 05','Инструкция test: проверка битов без сохранения результата','test DST, SRC логически вычисляет DST & SRC, обновляет флаги и не меняет операнды. CF = OF = 0.','test удобен, когда нужен только факт:\nноль или нет, бит установлен или нет.')
rect(42,188,1196,76,MINT,LINE,r=10)
txt(57,201,1166,48,'test eax, eax   # проверить число на ноль, не изменяя eax',28,'Mono',CODE,'center')
label(42,286,575,'Проверка на ноль')
annotated(42,324,575,145,[('test eax, eax','флаги от eax & eax'),('jz .Lzero','ZF = 1: число равно 0')],22,292)
label(655,286,583,'Проверка бита / чётности')
annotated(655,324,583,145,[('test eax, 1','проверить младший бит'),('jnz .Lodd','ZF = 0: число нечётное')],22,300)
card(42,472,1196,140,'Когда test полезнее cmp',['Если нужен только факт: ноль / не ноль или состояние отдельных битов.','Например: test eax, eax и test eax, 1.'],PALE,24,20)
end()

start('Повторение / семинар 05','Как из cmp/test и jcc получаются if и while','Условие в C распадается на две части:\nсначала выставить флаги, затем прочитать их переходом.','Цикл — это условие плюс переход назад.')
label(42,190,575,'Условие: if (x < 0) x = 0;')
label(655,190,583,'Цикл: while (n > 0) --n;')
annotated(42,228,575,214,[('cmp eax, 0','x - 0: флаги'),('jge .Lend','x >= 0: пропуск'),('mov eax, 0','иначе x = 0'),('.Lend:','продолжение')],22,252)
annotated(655,228,583,214,[('.Lloop:','начало итерации'),('cmp ecx, 0','n - 0: флаги'),('jle .Ldone','n <= 0: выход'),('dec ecx','тело: --n'),('jmp .Lloop','назад к проверке'),('.Ldone:','после цикла')],22,278)
txt(42,468,1196,34,'jmp возвращает выполнение назад; jcc решает, входить ли в ветку или идти дальше.',22,'Body',MUT,'center')
txt(42,530,1196,37,'jz/je: ZF = 1    jnz/jne: ZF = 0    jge: SF = OF    jle: ZF = 1 или SF ≠ OF',23,'Body',MUT,'center')
end()
start(I,'Как связать C и ассемблер в одной программе?','На предыдущем семинаре писали main на ассемблере. Теперь реализуем отдельные функции.','ISA задаёт инструкции, ABI задаёт правила взаимодействия уже скомпилированных функций.')
code(42,196,530,134,['// main.c','int64_t result = calculate(...);'],25)
code(708,196,530,164,['# calculate.S','calculate:','    ...','    ret'],24)
arrow(572,263,708,263)
card(42,383,530,195,'Что должен знать вызывающий?',['Куда положить аргументы?','Где получить результат?'],PALE)
card(708,383,530,195,'Что обязана сделать функция?',['Какие регистры можно менять?','Как вернуть управление?'],MINT)
end()
start(I,'Где в памяти находятся код и данные?','Типичная схема адресного пространства Linux. Адреса условные, растут сверху вниз.','Стек — не секция ELF; его память используется во время исполнения программы.')
stack(42,195,565,[('низкие','.text / код',PALE),('', '.rodata / константы',PALE),('', '.data / данные',GOLD),('', '.bss / нули',GOLD),('', 'куча / mmap',WHITE),('', '...',WHITE),('высокие','стек',MINT)],57)
card(658,195,580,182,'В файле ELF',['.text: инструкции, обычно R-X','.rodata: константы, обычно R--'],PALE,27,24)
card(658,397,580,191,'Изменяемые данные',['.data: начальные значения, RW-','.bss: нули, RW-, без байтов данных'],GOLD,27,24)
end()
start(I,'Как описать данные на ассемблере?','Директивы задают байты для ассемблера, а не инструкции, которые исполняет CPU.','Форматные строки scanf и printf должны завершаться нулевым байтом.')
table(42,198,[345,375,476],[['Директива','Размер / смысл','Пример'],['.byte / .word','1 / 2 байта','.word -2'],['.int / .quad','4 / 8 байт','.quad 42'],['.skip N','N байтов','.skip 16'],['.ascii','без завершающего нуля','.ascii "abc"'],['.asciz','с завершающим нулём','.asciz "%d"']],65,25,(0,2))
end()
start(I,'Адрес и значение — разные вещи','Как и в C: p — адрес, *p — значение объекта. Адреса в байтах.', 'mov edx,[rax] читает память; lea вычисляет адрес без чтения данных.')
code(42,194,548,166,['# rbx = 0x1000, rcx = 2','lea rax, [rbx + rcx*4]','mov edx, [rax]'],26)
stack(635,195,600,[('0x1000','a[0] = 10',PALE),('0x1004','a[1] = 20',PALE),('0x1008','a[2] = 30',MINT)],79)
card(42,395,548,180,'Эффективный адрес',['base + index × scale + disp','scale: 1, 2, 4, 8'],GOLD,27,26)
card(635,455,600,120,'Результат',['rax = 0x1008; edx = 30'],MINT,26,25)
end()
start(I,'Сколько байтов читает mov?','[rax] — адрес в памяти. Слова byte/word/dword/qword ptr — указание размера операнда в Intel-синтаксисе.','ptr — часть записи ассемблера, не инструкция CPU и не отдельная переменная-указатель.')
table(42,190,[380,155,661],[['Операнд памяти','Байты','Пример с явным размером'],['byte ptr [rax]','1','mov al, byte ptr [rax]'],['word ptr [rax]','2','mov ax, word ptr [rax]'],['dword ptr [rax]','4','mov esi, dword ptr [rax]'],['qword ptr [rax]','8','mov r10, qword ptr [rax]']],62,25,(0,2))
card(42,516,580,105,'esi задаёт размер: 4 байта','mov esi, [rax]  # размер выводится',PALE,24,21)
card(658,516,580,105,'Константа 42 не задаёт размер','mov dword ptr [rax], 42',GOLD,24,21)
end()
start(I,'Зачем процессору стек?','Стек — область памяти; rsp хранит адрес вершины. Новые данные размещаются по меньшим адресам.','push: уменьшить rsp на 8 и записать; pop: прочитать 8 байтов и увеличить rsp на 8.')
label(42,190,540,'До push rax  (rax = 42)');label(680,190,558,'После push rax')
stack(42,247,540,[('0x0ff8','свободно',WHITE),('0x1000','старые данные',PALE),('0x1008','старые данные',PALE)],78)
stack(680,247,558,[('0x0ff8','42',MINT),('0x1000','старые данные',PALE),('0x1008','старые данные',PALE)],78)
arrow(582,365,670,365)
pill(42,519,540,64,'rsp = 0x1000',PALE);pill(680,519,558,64,'rsp = 0x0ff8',MINT)
end()
start(I,'call: запомнить, куда нужно вернуться','Обычный jmp не сохраняет адрес возврата. call записывает адрес следующей инструкции в стек.','Для вложенных вызовов каждый call сохраняет свой адрес возврата отдельно.')
code(42,195,510,200,['0x4000: call f','0x4005: ...','# f начинается с 0x5000'],26)
stack(630,210,608,[('0x0ff8','0x4005 (возврат)',MINT),('0x1000','данные caller',PALE)],90)
card(42,420,510,156,'После call',['RIP = 0x5000','RSP = 0x0ff8'],PALE)
card(630,420,608,156,'После ret',['RIP = [rsp] = 0x4005','RSP = 0x1000'],MINT)
end()
start(I,'Что определяет System V AMD64 ABI?','Linux x86-64; правила для обычных целочисленных аргументов и указателей.','ABI — Application Binary Interface. ISA не определяет, в каком регистре передать первый аргумент.')
for i,r in enumerate(['rdi','rsi','rdx','rcx','r8','r9']):
    x=42+i*200;txt(x,196,190,33,f'Аргумент {i+1}',22,'Bold',MUT,'center');pill(x,238,190,76,r,PALE,31)
card(42,355,580,220,'Аргументы 7, 8, …',['Передаются через стек.','Аргумент 7 — по меньшему адресу.','Память убирает вызывающий.'],GOLD,28,25)
card(644,355,594,220,'Результат',['Обычный int64_t — rax.','Для int32_t — eax.','Вещественные аргументы: xmm0–7.'],MINT,28,25)
end()
start(I,'Какие регистры переживают вызов?','Caller — вызывающая функция. Callee — вызываемая функция.','Если callee меняет r12, она обязана сохранить и восстановить исходное 64-битное значение.')
card(42,198,580,360,'Caller-saved',['rax, rcx, rdx, rsi, rdi','r8, r9, r10, r11','','После call значения могут измениться.','Нужное значение сохраняет caller.'],PALE,30,27)
card(658,198,580,360,'Callee-saved',['rbx, rbp, r12, r13, r14, r15','','Если callee их использует, она','возвращает исходные значения.','rsp тоже восстанавливается.'],MINT,30,27)
end()
start(I,'Почему нужен отдельный кадр функции?','Пример: две локальные переменные int64_t (8 + 8 = 16 байтов). rbp — стабильная база кадра.','sub rsp,16 резервирует место, но не инициализирует его. В calculate локальные не нужны.')
annotated(42,192,625,209,[('push rbp','сохранить старый rbp'),('mov rbp, rsp','зафиксировать базу'),('sub rsp, 16','выделить 16 байтов'),('mov [rbp-8], rax','записать a (8 байтов)'),('mov [rbp-16], rdx','записать b (8 байтов)')],23,275)
annotated(42,426,625,158,[('mov rsp, rbp','освободить локальные'),('pop rbp','восстановить базу'),('ret','вернуться к caller')],24,275)
label(714,190,524,'После выделения и записи')
stack(710,240,528,[('[rbp-16]','b (8 байт)',MINT),('[rbp-8]','a (8 байт)',MINT),('[rbp]','старый rbp',GOLD),('[rbp+8]','адрес возврата',PALE)],72)
txt(714,536,524,35,'До sub: rsp = rbp',24,'Mono',MUT,'center')
txt(714,575,524,35,'После sub: rsp = rbp − 16',24,'Mono',TEAL,'center')
end()
start(I,'Выравнивание стека: считаем остаток','Перед каждым call: rsp mod 16 = 0. На входе функции: rsp mod 16 = 8.','В отличие от прошлого simpleio, при прямом вызове libc соблюдаем ABI сами.')
table(42,194,[470,310,416],[['Действие','rsp (условно)','rsp mod 16'],['перед call','0x1000','0'],['call: −8','0x0ff8','8'],['push rbp: −8','0x0ff0','0'],['push r12: −8','0x0fe8','8'],['sub rsp, 8','0x0fe0','0']],65,27,(1,2))
end()
start(A,'Задача 1. Функция с восемью аргументами','Реализовать calculate на ассемблере. main на C читает восемь чисел и вызывает её.','Гарантировано отсутствие переполнения. Нужен стандартный пролог и эпилог.')
code(42,190,1196,155,['int64_t calculate(int64_t a, int64_t b, int64_t c, int64_t d,','                  int64_t e, int64_t f, int64_t x, int64_t y);'],26)
rect(42,368,1196,94,GOLD,LINE,r=10);txt(62,382,1156,66,'x * (y + 1) + (a + b + c + d + e + f)',38,'Mono',INK,'center')
card(42,484,580,130,'Ввод','1 2 3 4 5 6 10 20',PALE,25,29);card(658,484,580,130,'Вывод','231',MINT,25,31)
end()
start(A,'Шаг 1. Раскладываем аргументы','Перед call компилятор C размещает аргументы согласно ABI. Адреса условные.','x и y занимают два восьмибайтовых слота. Они принадлежат вызывающей функции.')
for i,(r,v) in enumerate(zip(['rdi','rsi','rdx','rcx','r8','r9'],['a = 1','b = 2','c = 3','d = 4','e = 5','f = 6'])):
    x=42+(i%3)*190;y=210+(i//3)*124;pill(x,y,180,48,r,PALE,26);pill(x,y+53,180,48,v,WHITE,23)
stack(640,214,598,[('0x1000','x = 10 / rsp',MINT),('0x1008','y = 20',MINT),('0x1010','кадр caller',PALE)],98)
end()
start(A,'Шаг 2. Где x и y после пролога?','call уже записал адрес возврата. push rbp добавил ещё 8 байтов, mov rbp,rsp зафиксировал базу.','[rbp + 16] — 7-й аргумент; [rbp + 24] — 8-й. Положительные смещения ведут к caller.')
stack(42,200,695,[('0x0ff0 / +0','старый rbp / rbp, rsp',GOLD),('0x0ff8 / +8','адрес возврата',PALE),('0x1000 / +16','x = 10',MINT),('0x1008 / +24','y = 20',MINT)],92)
annotated(780,203,458,165,[('push rbp','сохранить rbp'),('mov rbp, rsp','база кадра')],21,205)
card(780,393,458,181,'Точка отсчёта',['rbp = rsp = 0x0ff0','x: 0x0ff0 + 16','y: 0x0ff0 + 24'],WHITE,25,24)
end()
start(A,'Шаг 3. Формы инструкций','Никаких обращений к libc из calculate: функция только вычисляет и возвращает число.','Используем r10/r11 как временные регистры; они caller-saved.')
table(42,193,[420,390,386],[['Форма (Intel)','Действие','Из решения'],['mov r64, m64','Прочитать 8 байтов','mov r10, [rbp+16]'],['add r64, imm','Прибавить константу','add r11, 1'],['imul r64, r64','Умножить','imul r10, r11'],['add r64, r64','Прибавить регистр','add rax, rsi'],['ret','Вернуться к caller','ret']],69,24,(0,2))
end()
start(A,'Шаг 4. Считаем выражение по частям','Пример: a..f = 1..6; x = 10, y = 20. Аргументы 1–6 пока не меняем.','Сумма и произведение объединяются в rax: это регистр возвращаемого значения.')
annotated(42,190,575,205,[('mov r10, [rbp+16]','r10 = x'),('mov r11, [rbp+24]','r11 = y'),('add r11, 1','y + 1'),('imul r10, r11','x * (y + 1)')],23,315)
annotated(42,410,575,205,[('mov rax, rdi','rax = a'),('add rax, rsi','+ b'),('add rax, rdx','+ c'),('add rax, rcx','+ d'),('add rax, r8','+ e'),('add rax, r9','+ f')],22,270)
card(665,190,573,205,'Произведение',['r11: 20 → 21','r10: 10 → 210'],GOLD,29,30)
card(665,410,573,205,'Сумма и результат',['rax: 1 → 3 → 6 → 10 → 15 → 21','add rax, r10 → 231'],MINT,29,25)
end()
program(A,'Полное решение: calculate.S','Часть 1/2 · пролог, чтение стековых аргументов и произведение.','Следующий слайд продолжает тот же файл, после imul.', '''.intel_syntax noprefix
.text
.global calculate

calculate:
    push rbp
    mov rbp, rsp

    mov r10, qword ptr [rbp + 16]
    mov r11, qword ptr [rbp + 24]
    add r11, 1
    imul r10, r11''',25)
program(A,'Полное решение: calculate.S','Часть 2/2 · сумма шести аргументов, результат и эпилог.','rbp восстановлен; rbx и r12–r15 не менялись. ret передаёт управление обратно в C.', '''    mov rax, rdi
    add rax, rsi
    add rax, rdx
    add rax, rcx
    add rax, r8
    add rax, r9

    add rax, r10

    mov rsp, rbp
    pop rbp
    ret''',25)
start(A,'Как вызвать calculate из C?','Учебный main.c — проверяет ввод и передаёт значения ассемблерной функции.','Объявление на C задаёт типы и порядок аргументов; реализация находится в calculate.S.')
annotated(42,185,1196,434,[
('#include <stdint.h>','Тип int64_t'),('#include <stdio.h>','scanf и printf'),
('int64_t calculate(int64_t a, int64_t b,','Объявление ASM-функции'),
('    int64_t c, int64_t d, int64_t e,','Аргументы 3–5'),
('    int64_t f, int64_t x, int64_t y);','Аргументы 6–8'),
('int main(void)','Точка входа на C'),('{','Начало тела'),
('    int64_t a, b, c, d, e, f, x, y;','Восемь переменных'),
('    if (scanf("%ld %ld %ld %ld %ld %ld %ld %ld",','Читаем 8 чисел'),
('        &a, &b, &c, &d, &e, &f, &x, &y) != 8) {','Передаём адреса; проверяем ввод'),
('        return 1;','При ошибке не вызываем ASM'),('    }','Конец проверки'),
('    printf("%ld\\n", calculate(a,b,c,d,e,f,x,y));','Вызов ASM и печать результата'),
('    return 0;','Успешное завершение'),('}','Конец main')],21,680)
end()
start(A,'Собираем и запускаем вручную','Начинаем в корне проекта. GCC компилирует C, ассемблирует .S и линкует их вместе.','-g добавляет отладочные данные; -o задаёт выходной файл. Makefile не нужен.')
code(42,193,1196,167,['cd src/01_calculate','gcc -g main.c calculate.S -o calculate','echo "1 2 3 4 5 6 10 20" | ./calculate'],27)
code(42,385,1196,84,['231'],32)
code(42,490,690,130,['gcc -g -c calculate.S -o calculate.o','objdump -d -Mintel calculate.o'],23)
rect(752,490,486,130,WHITE,LINE,r=8)
txt(770,500,450,110,['-c: без линковки','-d: дизассемблирование','-Mintel: Intel-синтаксис'],24,'Body')
end()
start(B,'Задача 2. Читаем числа, выводим наоборот','void process(void); main написан на C. Ввод через scanf, вывод через printf.','Число элементов неизвестно. Все числа храним в стеке, без глобальных переменных и рекурсии.')
card(42,198,540,180,'Ввод',['1 2 3 4','затем EOF'],PALE,30,30)
card(698,198,540,180,'Вывод',['4  3  2  1','каждое на отдельной строке'],MINT,30,30)
arrow(582,288,698,288)
card(42,416,1196,179,'Два этапа',['1. Пока scanf вернул 1, сохраняем очередное число в стеке.','2. Пока стек содержит наши числа, печатаем последнее и убираем его.'],GOLD,29,27)
end()
start(B,'Что получает scanf, а что получает printf?','На прошлом семинаре simpleio скрывала детали. Теперь вызываем libc непосредственно.','Обе функции variadic: перед каждым вызовом xor eax,eax (AL = 0: нет XMM-аргументов).')
annotated(42,195,574,120,[('int x;','4 байта для числа'),('scanf("%d", &x);','запись по адресу')],22,290)
annotated(664,195,574,120,[('printf("%d\\n", x);','вывод значения')],22,310)
card(42,350,574,238,'scanf',['rdi = адрес формата','rsi = адрес x','eax после call = число чтений','1 — успех'],PALE,29,27)
card(664,350,574,238,'printf',['rdi = адрес формата','esi = значение x','eax после call = результат вывода','Не используем его в алгоритме.'],MINT,29,25)
end()
start(B,'Где хранить строки форматов?','Размещаем константы в .rodata. Метки обозначают адрес первого байта.','lea rdi,[rip+.Lin] вычисляет адрес строки. CPU использует RIP следующей инструкции и смещение.')
annotated(42,194,570,230,[('.section .rodata','константы'),('.Lin:','адрес формата'),('    .asciz "%d"','ввод + NUL'),('.Lout:','адрес формата'),('    .asciz "%d\\n"','вывод + LF + NUL')],22,280)
stack(650,194,588,[('0x2000','25  %',PALE),('0x2001','64  d',PALE),('0x2002','00  NUL',MINT),('0x2003','25  %',PALE),('0x2004','64  d',PALE),('0x2005','0a  LF',PALE),('0x2006','00  NUL',MINT)],53)
annotated(42,456,570,136,[('lea rdi, [rip + .Lin]','адрес 0x2000')],22,340)
end()
start(B,'Шаг 1. Подготовить кадр и счётчик','r12 хранит число успешно прочитанных, ещё не выведенных элементов.','После push r12 нужно компенсировать 8 байтов. Теперь перед любым call rsp mod 16 = 0.')
annotated(42,194,565,248,[('push rbp','сохранить rbp'),('mov rbp, rsp','база кадра'),('',''),('push r12','сохранить r12'),('sub rsp, 8','выровнять rsp'),('xor r12d, r12d','счётчик = 0')],22,265)
stack(644,195,594,[('[rbp-16]','padding / rsp',GOLD),('[rbp-8]','старый r12',GOLD),('[rbp]','старый rbp',PALE),('[rbp+8]','адрес возврата',PALE)],81)
card(42,467,565,126,'Начальное состояние',['r12 = 0; rsp = rbp − 16'],MINT,25,25)
end()
start(B,'Шаг 2. Выделить место для одного числа','int занимает 4 байта, но мы резервируем 16, чтобы не пересчитывать выравнивание в цикле.','16-байтовый слот: 4 байта числа + 12 неиспользуемых байтов. Память не инициализируется sub.')
annotated(42,194,535,173,[('sub rsp, 16','новый слот'),('lea rdi, [rip + .Lin]','адрес формата'),('mov rsi, rsp','адрес int')],21,300)
stack(625,195,613,[('[rsp]','4 байта: будущий int',MINT),('[rsp+4..15]','12 байтов: запас',GOLD),('[rsp+16]','padding кадра',WHITE),('[rsp+24]','старый r12',PALE)],85)
card(42,390,535,194,'Перед scanf',['rdi → строка "%d"','rsi = rsp → место для x','rsp mod 16 = 0'],PALE,27,26)
end()
start(B,'Шаг 3. scanf записывает число по адресу','Вводим 1. До вызова rdi и rsi содержат адреса; после вызова проверяем eax. Адреса условные.','scanf пишет четыре байта по rsi; eax = 1 означает успех, а не само прочитанное число.')
annotated(42,187,1196,130,['xor eax, eax','call scanf','cmp eax, 1'],25,570)
label(42,327,420,'До вызова: регистры');label(680,327,558,'Память')
pill(42,370,430,72,'rdi = 0x2000',PALE,27)
arrow(472,406,680,406)
rect(680,370,558,72,PALE,LINE,r=8);txt(694,376,530,60,'.Lin: 25 64 00  /  "%d"',26,'Mono',INK,'center')
pill(42,464,430,72,'rsi = rsp = 0x0fd0',PALE,27)
arrow(472,500,680,500)
rect(680,464,558,72,MINT,LINE,r=8);txt(694,470,530,60,'После: 01 00 00 00 (int 1)',25,'Mono',INK,'center')
rect(42,563,1196,53,MINT,LINE,r=8);txt(60,569,1160,41,'После call: eax = 1; r12 сохранён. rdi и rsi могли измениться.',25,'Body',INK,'center')
end()
start(B,'Шаг 4. Повторяем чтение до отказа','Каждая успешная итерация оставляет слот в стеке и увеличивает r12. Адреса растут вниз.','После четырёх успешных чтений r12 = 4. Последний элемент лежит на вершине.')
annotated(42,194,520,194,[('cmp eax, 1','проверка ввода'),('jne .Linput_done','ошибка / EOF'),('',''),('inc r12','+1 элемент'),('jmp .Lread','читать снова')],21,275)
stack(615,194,623,[('[rbp-80]','4 / rsp',MINT),('[rbp-64]','3',MINT),('[rbp-48]','2',MINT),('[rbp-32]','1',MINT),('[rbp-16]','padding кадра',GOLD),('[rbp-8]','старый r12',PALE)],67)
card(42,420,520,166,'Инвариант',['r12 = число слотов с данными','rsp = адрес последнего int'],WHITE,26,24)
end()
start(B,'Шаг 5. Отменить неудачную попытку','scanf вернул не 1 (например, EOF или нечисловой токен). Последний слот не содержит числа.','Убираем неудачный слот; r12 = 4. Не читаем неинициализированную память.')
label(42,185,550,'До add rsp, 16');label(660,185,578,'После add rsp, 16')
stack(42,232,550,[('rbp−96','неудачный / rsp',GOLD),('rbp−80','4',MINT),('rbp−64','3',MINT),('rbp−48','2',MINT),('rbp−32','1',MINT)],68)
stack(660,232,578,[('rbp−96','свободно',WHITE),('rbp−80','4 / rsp',MINT),('rbp−64','3',MINT),('rbp−48','2',MINT),('rbp−32','1',MINT)],68)
arrow(592,267,660,267)
end()
start(B,'Шаг 6. Печатаем и снимаем вершину','Если r12 = 0 — печатать нечего. Иначе передаём printf значение из вершины.','В отличие от scanf, printf получает значение в esi, не адрес. Слот убираем только после call.')
annotated(42,192,605,340,[('test r12, r12','проверить r12'),('jz .Ldone','0: выход'),('',''),('lea rdi, [rip + .Lout]','адрес формата'),('mov esi, dword ptr [rsp]','значение int'),('xor eax, eax','AL = 0'),('call printf','вывести число'),('',''),('add rsp, 16','убрать слот'),('dec r12','−1 элемент')],21,345)
stack(680,195,558,[('rbp−80','4 → напечатано',GOLD),('rbp−64','3 / новый rsp',MINT),('rbp−48','2',MINT),('rbp−32','1',MINT)],85)
pill(680,553,558,56,'r12: 4 → 3',MINT,29)
end()
start(B,'Шаг 7. Восстановить кадр и вернуться','После вывода последнего числа r12 = 0, динамических слотов больше нет.','Восстанавливаем r12 и rbp, затем ret снимает адрес возврата. main продолжает работу.')
stack(42,195,620,[('[rbp-16]','padding / rsp',GOLD),('[rbp-8]','старый r12',GOLD),('[rbp]','старый rbp',PALE),('[rbp+8]','адрес возврата',PALE)],92)
annotated(710,195,528,248,[('add rsp, 8','убрать отступ'),('pop r12','вернуть r12'),('mov rsp, rbp','сбросить rsp'),('pop rbp','вернуть rbp'),('ret','возврат в C')],23,250)
card(710,468,528,127,'После ret',['rsp = прежний rsp caller'],MINT,25,25)
end()
start(B,'Два цикла: куда переходить?','Управление следует условию, а не расположению блоков на странице.','При пустом вводе сразу переходим к .Ldone; при успешном выводе возвращаемся к .Lprint.')
# Explicit routed arrows with conditions away from the routes.
pill(120,196,470,60,'.Lread: sub rsp,16; scanf',PALE,25);pill(120,300,470,65,'cmp eax, 1',GOLD,27)
arrow(355,256,355,300);pill(120,410,470,65,'inc r12',MINT,26);arrow(355,365,355,410)
txt(372,369,205,32,'равно 1',21,'Body',TEAL)
route([(120,442),(72,442),(72,226),(120,226)])
route([(590,332),(640,332),(640,226),(690,226)])
txt(510,264,112,30,'не 1',20,'Body',MUT,'center')
pill(690,196,548,60,'.Linput_done: add rsp,16',GOLD,24)
arrow(964,256,964,300);pill(690,300,548,65,'.Lprint: test r12,r12',PALE,25)
arrow(964,365,964,410);txt(982,372,205,32,'не 0',21,'Body',TEAL)
pill(690,410,548,65,'printf; add rsp,16; dec r12',MINT,22)
route([(1238,442),(1253,442),(1253,332),(1238,332)])
route([(690,332),(665,332),(665,555),(690,555)])
txt(600,485,62,32,'0',20,'Body',MUT,'center');pill(690,524,548,62,'.Ldone: эпилог, ret',PALE,25)
end()
start(B,'Формы новых инструкций','Все формы ниже встречаются в process.S или прямо объясняют его работу.','cmp eax,1 проверяет результат чтения; test r12,r12 проверяет число оставшихся элементов.')
table(42,194,[465,369,362],[['Форма','Действие','Пример'],['sub/add r64, imm','Сдвинуть вершину','sub rsp, 16'],['lea r64, [addr]','Вычислить адрес','lea rdi,[rip+.Lin]'],['mov r32, m32','Прочитать 4 байта','mov esi,[rsp]'],['cmp r32, imm / jne','Переход при ZF = 0','cmp eax, 1'],['test r64,r64 / jz','Переход при ZF = 1','test r12,r12'],['inc/dec r64','Счётчик ±1','dec r12']],59,23,(0,2))
end()
program(B,'Полное решение: process.S','Часть 1/4 · форматы и пролог. Следующий слайд — цикл чтения.','r12 сохранён; выравнивающий промежуток 8 байтов компенсирует push r12.', '''.intel_syntax noprefix
.section .rodata
.Lin:  .asciz "%d"
.Lout: .asciz "%d\\n"

.text
.global process
process:
    push rbp
    mov rbp, rsp
    push r12
    sub rsp, 8
    xor r12d, r12d''',23)
program(B,'Полное решение: process.S','Часть 2/4 · цикл чтения до первого неудачного scanf.','Резервируем слот до scanf, оставляем его только при успехе.', '''.Lread:
    sub rsp, 16
    lea rdi, [rip + .Lin]
    mov rsi, rsp
    xor eax, eax
    call scanf
    cmp eax, 1
    jne .Linput_done
    inc r12
    jmp .Lread
.Linput_done:
    add rsp, 16''',24)
program(B,'Полное решение: process.S','Часть 3/4 · вывод в обратном порядке. Эпилог на следующем слайде.','Проверяем r12 до чтения вершины; после printf снимаем слот и повторяем.', '''.Lprint:
    test r12, r12
    jz .Ldone

    lea rdi, [rip + .Lout]
    mov esi, dword ptr [rsp]
    xor eax, eax
    call printf

    add rsp, 16
    dec r12
    jmp .Lprint''',24)
start(B,'Полное решение: эпилог и main.c','Часть 4/4. Драйвер C не занимается вводом и выводом.','В отличие от прошлого семинара, наша функция обязана вернуться в main: call finish здесь не нужен.')
annotated(42,190,1196,426,['.Ldone:','    add rsp, 8','    pop r12','    mov rsp, rbp','    pop rbp','    ret','// main.c','void process(void);','int main(void)','{','    process();','    return 0;','}'],23,530)
end()
start(B,'Проверяем результат вручную','Снова из корня проекта. Ввод можно завершить Ctrl+D на пустой строке.','Проверить обычный ввод, пустой ввод, отрицательные числа и остановку на нечисловом токене.')
code(42,194,1196,170,['cd src/02_process','gcc -g main.c process.S -o process','echo "1 2 3 4" | ./process'],28)
code(42,390,480,220,['4','3','2','1'],32)
code(570,390,668,220,['echo "2 -5 bad 9" | ./process','-5','2','# После bad ввод прекращается.'],25)
end()
start('Итоги','Что теперь нужно уметь?','Две задачи показали две стороны одного соглашения: принимать вызов из C и вызывать libc из ASM.','Перед каждым call проверяем rsp mod 16 = 0; возвращаем callee-saved регистры и управление.')
card(42,194,580,405,'calculate',['Первые 6 аргументов — регистры.','Остальные — стек.','rbp — база кадра.','rax — результат.','Пролог / эпилог.'],PALE,30,28)
card(658,194,580,405,'process',['.rodata и RIP-relative lea.','scanf: адрес, printf: значение.','AL = 0 для variadic.','Сохранение r12 и выравнивание.','Стек как LIFO-структура.'],MINT,30,27)
end()
c.save()
(ROOT/'slides/index.md').write_text('# Оглавление слайдов\n\n'+ '\n'.join(f'{n}. **{sec}** — {title}' for n,sec,title in titles)+'\n')
print(f'Сгенерировано {page} слайдов')
