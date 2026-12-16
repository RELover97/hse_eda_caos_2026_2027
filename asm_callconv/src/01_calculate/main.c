#include <stdint.h>
#include <stdio.h>

/* Linux x86-64 (LP64): int64_t — long, поэтому используем %ld. */
int64_t calculate(int64_t a, int64_t b, int64_t c, int64_t d,
                  int64_t e, int64_t f, int64_t x, int64_t y);

int main(void)
{
    int64_t a, b, c, d, e, f, x, y;

    /* Защита C-драйвера от неполного ввода; не часть ASM-задачи. */
    if (scanf("%ld %ld %ld %ld %ld %ld %ld %ld",
              &a, &b, &c, &d, &e, &f, &x, &y) != 8) {
        return 1;
    }

    printf("%ld\n", calculate(a, b, c, d, e, f, x, y));
    return 0;
}
