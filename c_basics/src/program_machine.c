#include <limits.h>
#include <stddef.h>
#include <stdio.h>

/* Structure padding is visible through sizeof and offsetof. */
struct Record {
  char mark;
  int amount;
  char terminator;
};

/* Only a real array, not a parameter that became a pointer, has this size. */
static size_t sum_elements(const int *values, size_t count) {
  size_t sum = 0U;
  for (size_t i = 0U; i < count; ++i) {
    /* The example deliberately contains only nonnegative small values. */
    sum += (size_t)values[i];
  }
  return sum;
}

#define MY_MACRO(a) ((a) + 1)

int main(int argc, char* argv[]) // int argc, char* argv[]
{
  for (int i = 0; i < argc; ++i) {
    printf("%s ", argv[i]);
  }
  printf("\n");

  int values[] = {2, 3, 5, 7};
  const size_t count = sizeof(values) / sizeof(values[0]);
  const int *pointer = values; /* Array-to-pointer conversion; decaying */
  char editable[] = "cat";     /* Four bytes including '\0'. */
  const char *literal = "cat"; /* Do not write through this pointer. */

  int x = MY_MACRO(1);

  printf("CHAR_BIT = %d\n", CHAR_BIT);

  printf("sizeof(char) = %zu\n", sizeof(char)); // size_t

  printf("sizeof(int) = %zu\n", sizeof(int));
  printf("sizeof(values) = %zu bytes, count = %zu\n", sizeof(values), count);
  printf("sizeof(pointer) = %zu bytes (pointer, not array)\n", sizeof(pointer));
  printf("sum = %zu\n", sum_elements(values, count));
  printf("sizeof(editable) = %zu, first = %c\n", sizeof(editable), editable[0]);
  printf("first literal character = %c\n", *literal);

  printf("_Alignof(struct Record) = %zu\n", _Alignof(struct Record));
  printf("sizeof(struct Record) = %zu\n", sizeof(struct Record));

  printf("offsets: mark=%zu, amount=%zu, terminator=%zu\n",
         offsetof(struct Record, mark), offsetof(struct Record, amount),
         offsetof(struct Record, terminator));

  return 0;
}
