#ifndef SEMINAR_SAT_SUB_H
#define SEMINAR_SAT_SUB_H

#include <stdint.h>

/* Saturating unsigned subtraction: max(first - second, 0).
 * Unlike ordinary uint32_t subtraction, negative mathematical results
 * are clamped to zero rather than wrapped modulo 2^32.
 */
uint32_t sat_sub(uint32_t first, uint32_t second);

#endif
