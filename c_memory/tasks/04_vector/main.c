#include <assert.h>
#include <stdbool.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

typedef struct {
    int *data;       // Начальный адрес выделенного массива, либо NULL.
    size_t size;     // Количество записанных элементов.
    size_t capacity; // Количество элементов, для которых выделено место.
} IntArray;

// Изменяем исходную структуру через указатель. При ошибке массив неизменен.
static bool append(IntArray *array, int value)
{
    if (array->size == array->capacity) {
        const size_t limit = SIZE_MAX / sizeof *array->data;
        if (array->capacity == limit) {
            return false; // Больше элементов представить невозможно.
        }
        // Удваиваем capacity, но не допускаем переполнения.
        size_t new_capacity = array->capacity == 0 ? 1 :
            (array->capacity > limit / 2 ? limit : array->capacity * 2);

        // Размер положителен. realloc(NULL, bytes) работает как malloc.
        int *tmp = realloc(array->data, new_capacity * sizeof *tmp);
        if (tmp == NULL) {
            return false; // Старый указатель и capacity не меняются.
        }
        // После успеха старый блок больше не используем.
        array->data = tmp;
        array->capacity = new_capacity;
    }
    // Инвариант: size < capacity, следовательно, есть свободная ячейка.
    array->data[array->size] = value;
    ++array->size;
    return true;
}

static void destroy(IntArray *array)
{
    free(array->data);
    // Восстанавливаем состояние пустого массива; повторный destroy безопасен.
    *array = (IntArray){0};
}

int main(void)
{
    IntArray array = {0};
    const int input[] = {10, 20, 30, 40, 50, 60, 70, 80, 90};
    const size_t n = sizeof input / sizeof input[0];
    for (size_t i = 0; i < n; ++i) {
        if (!append(&array, input[i])) {
            destroy(&array);
            return 1;
        }
        assert(array.size == i + 1 && array.size <= array.capacity);
        printf("append %d: size=%zu capacity=%zu\n", input[i], array.size, array.capacity);
    }
    for (size_t i = 0; i < n; ++i) {
        assert(array.data[i] == input[i]); // Данные пережили все realloc.
    }
    destroy(&array);
    assert(array.data == NULL && array.size == 0 && array.capacity == 0);
    destroy(&array);
    return 0;
}
