#include "counter.h"
#include <stdio.h>

int shared = 0;        // Единственное определение общего объекта.
static int hidden = 0; // Имя доступно только в этой единице трансляции.

void count_call(void) {
  int local = 0;        // Новый объект при каждом входе в блок.
  static int total = 0; // Один объект на всё время работы программы.
  ++local;
  ++total;
  ++hidden;
  ++shared;
  printf("local=%d total=%d shared=%d\n", local, total, shared);
}

int hidden_count(void) {
  // Другой файл может получить значение через публичную функцию.
  return hidden;
}
