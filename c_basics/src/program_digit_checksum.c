#include <ctype.h>
#include <stdio.h>
#include <stdlib.h>

/* Read an arbitrary byte stream; it is NOT necessarily text and may contain
 * '\0' or bytes greater than 127. The answer is the sum of ASCII decimal
 * digit values modulo 10 (a checksum in the range 0..9).
 */
int main(void)
{
    unsigned checksum = 0U;
    int byte_value = 0;

    /* getchar returns int: 0..UCHAR_MAX for data, or EOF as a sentinel.
     * 'char' cannot represent all of these values and EOF distinctly.
     */
    while ((byte_value = getchar()) != EOF) {
        /* The explicit range enforces ASCII digits only. The ctype call
         * illustrates its required unsigned-char/EOF argument contract.
         * The range and ctype checks agree on the target ASCII systems.
         */
        if (byte_value >= '0' && byte_value <= '9' &&
            isdigit((unsigned char)byte_value)) {
            const unsigned digit = (unsigned)(byte_value - '0');
            /* checksum <= 9 and digit <= 9: no overflowing accumulator. */
            checksum = (checksum + digit) % 10U;
        }
    }

    /* getchar also returns EOF for an input error. Distinguish with ferror. */
    if (ferror(stdin)) {
        fputs("error: failed to read input\n", stderr);
        return EXIT_FAILURE;
    }
    if (printf("%u\n", checksum) < 0 || fflush(stdout) == EOF) {
        fputs("error: failed to write output\n", stderr);
        return EXIT_FAILURE;
    }
    return EXIT_SUCCESS;
}
