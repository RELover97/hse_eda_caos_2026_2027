"""Проверки готовых программ. Запуск из корня проекта через make check."""
from pathlib import Path
import random
import re
import subprocess

ROOT = Path(__file__).resolve().parents[1]
checks = 0

def run(name, args=(), data=b'', expected=None, bad=False):
    global checks
    p = subprocess.run([str(ROOT/'build'/name), *map(str, args)], input=data,
                       stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=5)
    if bad:
        assert p.returncode > 0, (name, args, data, p.returncode, p.stderr)
        assert b'AddressSanitizer' not in p.stderr and b'runtime error:' not in p.stderr, p.stderr
    else:
        assert p.returncode == 0, (name, p.returncode, p.stderr)
        assert not p.stderr, (name, p.stderr)
        if expected is not None:
            assert p.stdout == expected, (name, p.stdout, expected)
    checks += 1
    return p.stdout

rng = random.Random(42)
for vals in [[], [0], [12,-3,5,-8], [-3,-5], [2147483647]*3, [-2147483648]*2,
             [2147483646,2147483646], [rng.randint(-2**31,2**31-1) for _ in range(500)]]:
    run('01_args', vals, expected=f'{sum(v for v in vals if v%2==0)}\n{sum(v for v in vals if v%2)}\n'.encode())
run('01_args', ['+12','-0','0003'], expected=b'12\n3\n')
for arg in ['','+','--2','1x',' 2','2 ','2147483648','-2147483649','9'*100]:
    run('01_args',[arg],bad=True)

maps = [list(range(8)),list(reversed(range(8))),[2,0,1,3,4,5,6,7]]
for _ in range(12):
    m=list(range(8));rng.shuffle(m);maps.append(m)
for m in maps:
    vals=list(range(256))
    # Независимый эталон: текстовая двоичная запись, обращённая к LSB-first.
    expected=[]
    for v in vals:
        bits=f'{v:08b}'[::-1]
        expected.append(int(''.join(bits[s] for s in m)[::-1],2))
    data=(' '.join(map(str,m))+'\n'+'\n'.join(map(str,vals))).encode()
    run('02_bits',data=data,expected=('\n'.join(map(str,expected))+'\n').encode())
    inverse=[m.index(i) for i in range(8)]
    data=(' '.join(map(str,inverse))+'\n'+'\n'.join(map(str,expected))).encode()
    run('02_bits',data=data,expected=('\n'.join(map(str,vals))+'\n').encode())
for data in [b'',b'0 1 2',b'0 1 2 3 4 5 6 6',b'0 1 2 3 4 5 6 8',b'0 1 2 3 4 5 6 7 -1',b'0 1 2 3 4 5 6 7 256',b'0 1 2 3 4 5 6 7 1x',b'0 1 2 3 4 5 6 7 '+b'9'*100]:
    run('02_bits',data=data,bad=True)
run('02_bits',data=b'0 1 2 3 4 5 6 7',expected=b'')

samples=[b'',b'a',b'e',b'ea',b'abec!green',b'abec\0green\xffx',b'ABCabc',b'eee',b'aeq!!', b'a'*100000+b'ez']
for _ in range(30):
    samples.append(bytes(rng.choice(b'abcdeefxyz\x00\xffABC123! ') for _ in range(rng.randrange(2000))))
for data in samples:
    words=re.findall(rb'[a-z]+',data)
    expected=max((len(w) for w in words if len(w)>=2 and w[-2:-1]==b'e'),default=0)
    run('03_words',data=data,expected=f'{expected}\n'.encode())

run('04_jobs',expected=b'1097 fix\n1095 alert\n97 log\n94 backup\n94 report\n')
out=run('04_callbacks')
lines=out.decode().splitlines(); assert lines[0]=='apply: 10 6'
numbers=list(map(int,lines[1].split())); assert numbers==sorted(numbers) and numbers[1:3]==[0,7]
out=run('00_argv',['12','-3','two words']); assert b'argc = 4\n' in out and b'argv[3] = "two words"' in out
print(f'OK: {checks} process checks')
