#include "counter.h"
#include <assert.h>
#include <stdio.h>

int main(void) {
  count_call();
  count_call();

  assert(shared == 2 && hidden_count() == 2);

  shared = 10; // Меняем тот же объект, который читает counter.c.

  count_call();

  assert(shared == 11 && hidden_count() == 3);

  printf("hidden via function: %d\n", hidden_count());

  return 0;
}
