#include <stdio.h>
#include <string.h>

int store_and_read(int *p, float *q);

int main(int argc, char **argv) {
  int x = 0;
  float y = 1.0f;
  if (argc == 2 && strcmp(argv[1], "ub") == 0) {
    // Выравнивание гарантируем отдельно: проблема именно в типе доступа.
    // Подход рассчитан на платформу с sizeof(int) == sizeof(float).
    _Static_assert(sizeof(int) == sizeof(float), "requires equal sizes");
    _Alignas(float) int value = 0;
    int result = store_and_read(&value, (float *)(void *)&value);
    printf("UB experiment: returned=%d\n", result);
  } else {
    int result = store_and_read(&x, &y);
    printf("valid call: returned=%d, x=%d, y=%.1f\n", result, x, (double)y);
    // Копирование представления через memcpy, а не несовместимый lvalue.
    unsigned char bytes[sizeof x];
    memcpy(bytes, &x, sizeof bytes);
    printf("first byte of x: %u\n", (unsigned)bytes[0]);
  }
  return 0;
}
