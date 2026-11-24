/*
  Напишите void copy_bytes(void *dst, const void *src, size_t n),
  которая копирует ровно n байтов из одной области памяти в другую.
  Области не пересекаются, доступны для чтения/записи соответственно
  и имеют достаточно места. Для n == 0 ничего делать не нужно.
  Нельзя пользоваться memcpy в реализации.
  Проверьте на массиве байтов и на массиве int.
*/

#include <assert.h>
#include <stddef.h>
#include <stdio.h>
#include <string.h>

// Контракт: области не пересекаются и содержат как минимум n доступных байтов.
static void copy_bytes(void *dst, const void *src, size_t n) {
  // В C преобразование void* в объектный указатель не требует каста.
  unsigned char *out = dst;
  const unsigned char *in = src;
  for (size_t i = 0; i < n; ++i) {
    *out = *in; // Копируем значение одного байта, не адрес.
    ++out;
    ++in;
  }
}

int main(void) {
  const unsigned char src[] = {0, 127, 255};
  unsigned char dst[sizeof src] = {0};

  copy_bytes(dst, src, sizeof(src));

  assert(memcmp(dst, src, sizeof(src)) == 0);

  printf("bytes: %u %u %u\n", (unsigned)dst[0], (unsigned)dst[1],
         (unsigned)dst[2]);

  const int numbers[] = {10, -20, 30};
  int copy[3] = {0};

  copy_bytes(copy, numbers, sizeof numbers);

  assert(copy[0] == 10 && copy[1] == -20 && copy[2] == 30);

  printf("ints: %d %d %d\n", copy[0], copy[1], copy[2]);

  copy_bytes(NULL, NULL, 0); // Нулевой размер: не разыменовываем указатели.

  // При перекрытии используем функцию с подходящим контрактом.
  char buf[] = "ABCD";

  memmove(buf + 1, buf, 3);

  assert(strcmp(buf, "AABC") == 0);

  printf("overlap with memmove: %s\n", buf);

  return 0;
}
