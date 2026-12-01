/* Демонстрация указателя на функцию и qsort обычного массива int.
 * Одинаковая функция apply вызывает разные операции по указателю. */
#include <limits.h>
#include <stdio.h>
#include <stdlib.h>

/* Две совместимые по типу функции. Здесь вызываются только с x = 5,
 * поэтому умножение и сложение не переполняются. */
static int double_small(int x)
{
    return x * 2;
}

static int add_one(int x)
{
    return x + 1;
}

/* operation — адрес функции int -> int; передача адреса позволяет
 * выбрать поведение apply в месте вызова, не меняя её реализацию. */
static int apply(int x, int (*operation)(int))
{
    // Косвенный вызов: какая функция выполнится, зависит от operation.
    return operation(x);
}

static int compare_ints(const void *lhs, const void *rhs)
{
    /* qsort передаёт адреса ЯЧЕЕК массива, здесь ячейки имеют тип int. */
    // Восстанавливаем тип адреса элемента и читаем число, не меняя его.
    int a = *(const int *)lhs;
    int b = *(const int *)rhs;
    return (a > b) - (a < b); /* Не a-b: оно может переполниться. */
}

int main(void)
{
    // Имя функции без () передаёт адрес, а не результат вызова.
    printf("apply: %d %d\n", apply(5, double_small), apply(5, add_one));
    int values[] = {INT_MAX, 0, INT_MIN, 7};
    size_t count = sizeof(values) / sizeof(values[0]);
    // Для int[] размер элемента — sizeof(int), сортируются сами числа.
    qsort(values, count, sizeof(values[0]), compare_ints);
    for (size_t i = 0; i < count; ++i) {
        printf("%d%s", values[i], i + 1 == count ? "\n" : " ");
    }
    return EXIT_SUCCESS;
}
