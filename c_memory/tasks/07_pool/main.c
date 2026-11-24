#include <assert.h>
#include <stdbool.h>
#include <stddef.h>
#include <stdio.h>

enum { SLOTS = 4 };

typedef struct {
    int data[SLOTS];
    bool used[SLOTS]; // Учебные метаданные: какой слот занят.
} Pool;

// Выдаём адрес свободной ячейки. Не выделяем память у ОС.
static int *pool_alloc(Pool *pool)
{
    for (size_t i = 0; i < SLOTS; ++i) {
        if (!pool->used[i]) {
            pool->used[i] = true;
            return &pool->data[i];
        }
    }
    return NULL;
}

// Принимаем адрес занятой ячейки, а не произвольный указатель.
// Сравниваем адреса на равенство: не вычитаем несвязанные указатели.
static bool pool_release(Pool *pool, int *p)
{
    for (size_t i = 0; i < SLOTS; ++i) {
        if (p == &pool->data[i] && pool->used[i]) {
            pool->used[i] = false;
            return true;
        }
    }
    return false;
}

int main(void)
{
    Pool pool = {0};
    int *p[SLOTS];
    for (size_t i = 0; i < SLOTS; ++i) {
        p[i] = pool_alloc(&pool);
        assert(p[i] != NULL);
        *p[i] = (int)i;
    }
    assert(pool_alloc(&pool) == NULL);
    bool ok = pool_release(&pool, p[1]);
    assert(ok);
    ok = pool_release(&pool, p[1]);
    assert(!ok); // Повторное освобождение до повторного выделения слота.
    int *reused = pool_alloc(&pool);
    assert(reused == p[1]); // Это обычный массив внутри pool; не системный free.
    *reused = 42;
    printf("reused slot: %d\n", *reused);
    for (size_t i = 0; i < SLOTS; ++i) {
        ok = pool_release(&pool, i == 1 ? reused : p[i]);
        assert(ok);
    }
    return 0;
}
