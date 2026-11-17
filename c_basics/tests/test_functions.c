#include "prefix_compare.h"
#include "squeeze_spaces.h"
#include "sat_sub.h"

#include <assert.h>
#include <limits.h>
#include <stddef.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>

static int sign(int value)
{
    if (value < 0) {
        return -1;
    }
    if (value > 0) {
        return 1;
    }
    return 0;
}

static void check_prefix(const char *a, const char *b, size_t length)
{
    const int got = compare_prefix(a, b, length);
    /* strncmp's result magnitude is unspecified: compare its sign only. */
    const int expected = strncmp(a, b, length);
    assert(sign(got) == sign(expected));
}

/* Deterministic PRNG for repeatable coverage of high byte values. */
static uint32_t rng_state = UINT32_C(0xDEADBEEF);

static uint32_t next_random(void)
{
    rng_state ^= rng_state << 13;
    rng_state ^= rng_state >> 17;
    rng_state ^= rng_state << 5;
    return rng_state;
}

static void test_prefix_compare(void)
{
    check_prefix("", "", 0U);
    check_prefix("", "", 7U);
    check_prefix("a", "", 7U);
    check_prefix("", "b", 7U);
    check_prefix("abZ", "abx", 0U);
    check_prefix("abZ", "abx", 2U);
    check_prefix("abZ", "abx", 3U);
    check_prefix("apple", "application", 12U);
    check_prefix("application", "apple", 12U);
    check_prefix("equal", "equal", 1000U);

    /* Explicit bytes >127 must be sorted by their unsigned value, even
     * with compiler option -fsigned-char. */
    const char high[] = {(char)0xFF, '\0'};
    const char low[] = {(char)0x01, '\0'};
    assert(compare_prefix(high, low, 1U) == 1);
    assert(compare_prefix(low, high, 1U) == -1);

    /* Randomized comparisons, still based on valid zero-terminated arrays. */
    for (unsigned trial = 0U; trial < 2000U; ++trial) {
        char a[24];
        char b[24];
        for (size_t i = 0U; i < sizeof(a) - 1U; ++i) {
            /* Exclude embedded '\0', then append exactly one terminator. */
            a[i] = (char)(next_random() % UCHAR_MAX + 1U);
            b[i] = (char)(next_random() % UCHAR_MAX + 1U);
        }
        a[sizeof(a) - 1U] = '\0';
        b[sizeof(b) - 1U] = '\0';
        check_prefix(a, b, (size_t)(next_random() % 32U));
    }
}


static void check_squeezed(const char *input, const char *expected)
{
    char buffer[128];
    assert(strlen(input) < sizeof(buffer));
    strcpy(buffer, input); /* Standard functions are allowed in tests. */
    char *original_address = buffer;
    squeeze_spaces(buffer);
    assert(original_address == buffer); /* No new memory was allocated. */
    assert(strcmp(buffer, expected) == 0);
}

static void test_squeeze_spaces(void)
{
    check_squeezed("", "");
    check_squeezed(" ", " ");
    check_squeezed("     ", " ");
    check_squeezed("A", "A");
    check_squeezed("A B", "A B");
    check_squeezed("A   B  C", "A B C");
    check_squeezed("   A B   ", " A B ");
    check_squeezed("a\tb   c", "a\tb c"); /* Tabs are NOT spaces. */
    check_squeezed("A   A   A", "A A A");

    /* Repeated random single-byte strings vs an independently written
     * indexing-based reference (allowed in test code, not in the solution).
     */
    for (unsigned trial = 0U; trial < 3000U; ++trial) {
        char input[60];
        char reference[60];
        const size_t length = (size_t)(next_random() % 59U);
        for (size_t i = 0U; i < length; ++i) {
            input[i] = (next_random() % 3U == 0U) ? ' ' :
                       (char)('a' + next_random() % 5U);
        }
        input[length] = '\0';

        size_t used = 0U;
        for (size_t i = 0U; i < length; ++i) {
            if (input[i] != ' ' || i == 0U || input[i - 1U] != ' ') {
                reference[used++] = input[i];
            }
        }
        reference[used] = '\0';
        check_squeezed(input, reference);
    }
}


static void test_saturating_subtract(void)
{
    assert(sat_sub(UINT32_C(0), UINT32_C(0)) == UINT32_C(0));
    assert(sat_sub(UINT32_C(3), UINT32_C(5)) == UINT32_C(0));
    assert(sat_sub(UINT32_C(8), UINT32_C(3)) == UINT32_C(5));
    assert(sat_sub(UINT32_MAX, UINT32_C(0)) == UINT32_MAX);
    assert(sat_sub(UINT32_C(0), UINT32_MAX) == UINT32_C(0));
    assert(sat_sub(UINT32_MAX, UINT32_MAX) == UINT32_C(0));
    assert(sat_sub(UINT32_MAX, UINT32_C(1)) == UINT32_MAX - UINT32_C(1));

    for (unsigned i = 0U; i < 10000U; ++i) {
        const uint32_t a = next_random();
        const uint32_t b = next_random();
        const uint32_t expected = (a < b) ? UINT32_C(0) : a - b;
        assert(sat_sub(a, b) == expected);
    }
}

int main(void)
{
    test_saturating_subtract();
    test_prefix_compare();
    test_squeeze_spaces();
    puts("C function tests: OK");
    return 0;
}
