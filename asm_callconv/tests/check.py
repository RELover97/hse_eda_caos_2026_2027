"""Проверки готовых бинарников; сборка вручную согласно README."""
from pathlib import Path
import random
import subprocess
import sys

build = Path(sys.argv[1] if len(sys.argv) > 1 else 'build').resolve()
rng = random.Random(603)
checks = 0

def run(name, data, expected):
    global checks
    p = subprocess.run([str(build / name)], input=data, text=True,
                       capture_output=True, timeout=5, check=True)
    assert p.stdout == expected, (name, data, p.stdout, expected)
    checks += 1

cases = [[1,2,3,4,5,6,10,20], [0]*8, [-1,-2,3,4,-5,6,-7,-8],
         [2**63-1,0,0,0,0,0,0,0], [-2**63,0,0,0,0,0,0,0],
         [0,0,0,0,0,0,2**63-1,0], [0,0,0,0,0,0,-2**63,0]]
cases += [[rng.randint(-10**8, 10**8) for _ in range(8)] for _ in range(100)]
for v in cases:
    a,b,c,d,e,f,x,y = v
    run('01_calculate', ' '.join(map(str,v))+'\n', str(x*(y+1)+sum(v[:6]))+'\n')
for v in [[],[0],[1,2,3,4],[-2147483648,2147483647], [5]*50,
          list(range(3000))] + [[rng.randint(-2**31,2**31-1) for _ in range(rng.randrange(100))] for _ in range(100)]:
    run('02_process',' '.join(map(str,v))+'\n',''.join(f'{x}\n' for x in reversed(v)))
run('02_process','1 2 bad 3\n','2\n1\n')
run('02_process','bad\n','')
run('02_process','1 -2','-2\n1\n')
print(f'OK: {checks} проверок')
