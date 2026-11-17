#include <limits.h>
#include <stdio.h>
#include <stdlib.h>

/* ceil((first + second) / 2), evaluated without a wider integer type.
 *
 * For each value x = 2 * (x / 2) + (x % 2).
 * The halves add up to at most UINT_MAX - 1; their remainder correction
 * is either 0 or 1, therefore the final addition cannot overflow.
 */
static unsigned ceil_average(unsigned first, unsigned second) {
  const unsigned halves = first / 2U + second / 2U;
  const unsigned remainders = first % 2U + second % 2U;
  const unsigned correction = (remainders + 1U) / 2U;
  return halves + correction;
}

int main(void) {
  unsigned first = 0U;
  unsigned second = 0U;

  /* %u expects unsigned int *, not an arbitrary integer pointer. */
  if (scanf("%u %u", &first, &second) != 2) {
    fputs("error: expected two unsigned integers\n", stderr);
    return EXIT_FAILURE;
  }

  const unsigned answer = ceil_average(first, second);

  printf("%u\n", answer);

  return EXIT_SUCCESS;
}
