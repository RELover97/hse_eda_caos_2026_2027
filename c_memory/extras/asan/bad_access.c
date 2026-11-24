#include <stdio.h>
#include <stdlib.h>
#include <string.h>

// Намеренно ошибочная программа, только для запуска с ASan.
int main(int argc, char **argv)
{
    if (argc != 2 || (strcmp(argv[1], "oob") != 0 && strcmp(argv[1], "uaf") != 0)) {
        fprintf(stderr, "usage: %s oob|uaf\n", argv[0]);
        return 2;
    }
    int *p = malloc(3 * sizeof *p);
    if (p == NULL) return 1;
    p[0] = 42;
    if (strcmp(argv[1], "oob") == 0) {
        p[3] = 123; // UB: четвёртая ячейка за пределами блока.
        printf("%d\n", p[3]);
        free(p);
    } else {
        free(p);
        printf("%d\n", p[0]); // UB: чтение после освобождения.
    }
    return 0;
}
