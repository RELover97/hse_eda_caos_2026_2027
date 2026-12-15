"""Проверки на корректных входах согласно условиям задач."""
import random
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
count = 0

def check(name, data, expected, status=0):
    global count
    p = subprocess.run([ROOT / 'build' / name], input=data, text=True,
                       capture_output=True, timeout=3)
    assert (p.returncode, p.stdout) == (status, expected), (name, data, p)
    count += 1

check('01_expression', '4 3 -2', '-14\n')
for a,b,c in [(2147483647,0,1),(-2147483648,0,1),(3,-3,-2147483648),(0,0,0)]:
    check('01_expression', f'{a} {b} {c}', f'{(a+b)*c}\n')
for n in [-2147483648,-5,0,1,3,100]:
    check('02_countdown', str(n), ''.join(f'{i}\n' for i in range(n,0,-1)))
for seq in [[], [0], [3,-2,5,-4,0], [2147483647,-2147483648], [1,2], [-3,-4]]:
    check('03_sign_sums', ' '.join(map(str,seq)), f'{sum(x for x in seq if x>=0)}\n{sum(x for x in seq if x<0)}\n')
rng = random.Random(42)
for _ in range(60):
    a,b,c = (rng.randint(-1000,1000) for _ in range(3))
    check('01_expression', f'{a} {b} {c}', f'{(a+b)*c}\n')
    seq = [rng.randint(-10000,10000) for _ in range(rng.randint(0,40))]
    check('03_sign_sums', ' '.join(map(str,seq)), f'{sum(x for x in seq if x>=0)}\n{sum(x for x in seq if x<0)}\n')
print(f'OK: {count} process checks')
