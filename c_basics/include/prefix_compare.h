#ifndef SEMINAR_PREFIX_COMPARE_H
#define SEMINAR_PREFIX_COMPARE_H

#include <stddef.h>

/* Compare at most max_chars bytes of two zero-terminated strings.
 * Result is -1, 0, or +1 (the sign matches standard strncmp).
 * Both pointers must designate valid, zero-terminated strings.
 * max_chars == 0 means the strings compare as equal.
 */
int compare_prefix(const char *first, const char *second, size_t max_chars);

#endif
