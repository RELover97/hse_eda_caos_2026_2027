#include "prefix_compare.h"

int compare_prefix(const char *first, const char *second, size_t max_chars)
{
    /* A pointer in this task refers to the byte currently being inspected.
     * A char's signedness is implementation-defined. Conversion to
     * unsigned char gives the byte ordering required by strncmp/strcmp.
     */
    while (max_chars > 0U) {
        const unsigned char a = (unsigned char)*first;
        const unsigned char b = (unsigned char)*second;

        /* A non-equal pair decides the lexicographic order immediately. */
        if (a != b) {
            return (a < b) ? -1 : 1;
        }

        /* Both are zero: the two strings ended at exactly the same point.
         * Avoid moving pointers beyond their terminating null bytes.
         */
        if (a == '\0') {
            return 0;
        }

        ++first; /* sizeof(char) == 1: move to the next character. */
        ++second;
        --max_chars; /* We've just compared one more position. */
    }
    return 0; /* No difference among the first max_chars positions. */
}
