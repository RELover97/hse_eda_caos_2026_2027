/* Демонстрация: аргументы программы — строки, а не числа.
 * Запуск: ./build/00_argv 12 -3 "two words"
 */
#include <stdio.h>
#include <stdlib.h>
int main(int argc, char *argv[])
{
    // argc включает имя запуска, а argv[argc] — NULL-сентинел.
    printf("argc = %d\n", argc);
    // Каждая ячейка argv хранит адрес отдельной C-строки.
    // %s печатает её до '\0'; сам NULL как строку не печатаем.
    for (int i = 0; i < argc; ++i) {
        printf("argv[%d] = \"%s\"\n", i, argv[i]);
    }
    printf("argv[argc] == NULL: %s\n", argv[argc] == NULL ? "yes" : "no");
    return EXIT_SUCCESS;
}
