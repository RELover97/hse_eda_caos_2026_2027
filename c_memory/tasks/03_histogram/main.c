#include <assert.h>
#include <stdbool.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

// Считаем, сколько оценок каждого вида (0..9) было получено.
// Возвращаем 0 при успехе, 1 при ошибке. fail_stage нужен только для
// воспроизводимой демонстрации очистки: 1/2 имитируют отказ аллокации.
static int histogram(const int *input, size_t n, unsigned fail_stage) {
  int *grades = NULL;
  size_t *counts = NULL;
  int rc = 1; // Пока не доказан успех, считаем операцию неуспешной.
  const size_t categories = 10;

  // Не допускаем переполнения при вычислении числа байтов.
  if (n == 0 || n > SIZE_MAX / sizeof *grades) {
    goto cleanup;
  }
  if (fail_stage != 1) {
    grades = malloc(n * sizeof *grades);
  }
  if (grades == NULL) {
    goto cleanup;
  }

  // calloc сразу зануляет счётчики; иначе ++counts[i] читал бы мусор.
  if (fail_stage != 2) {
    counts = calloc(categories, sizeof *counts);
  }
  if (counts == NULL) {
    goto cleanup;
  }

  for (size_t i = 0; i < n; ++i) {
    grades[i] = input[i]; // Каждая ячейка записана до чтения.
    if (grades[i] < 0 || grades[i] >= (int)categories) {
      goto cleanup;
    }
    ++counts[grades[i]];
  }
  for (size_t i = 0; i < categories; ++i) {
    if (counts[i] != 0) {
      printf("grade %zu: %zu\n", i, counts[i]);
    }
  }
  rc = 0;

cleanup:
  // Освобождаем только начальные адреса блоков, каждый ровно один раз.
  // free(NULL) ничего не делает: работает при любой стадии отказа.
  free(counts);
  free(grades);
  return rc;
}

int main(void) {
  const int grades[] = {8, 6, 8, 9, 6, 0};
  const size_t n = sizeof grades / sizeof grades[0];

  int rc = histogram(grades, n, 0);

  assert(rc == 0);

  // Проверяем путь очистки без реального исчерпания памяти.
  rc = histogram(grades, n, 1);
  assert(rc == 1);
  rc = histogram(grades, n, 2);
  assert(rc == 1);
  const int invalid[] = {8, 10};
  rc = histogram(invalid, 2, 0);
  assert(rc == 1);
  rc = histogram(NULL, 0, 0);
  assert(rc == 1);
  puts("cleanup paths: OK");
  return 0;
}
