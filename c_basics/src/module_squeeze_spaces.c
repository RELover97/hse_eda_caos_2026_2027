#include "squeeze_spaces.h"

void squeeze_spaces(char *text)
{
    char *read_cursor = text;  /* Next original character to inspect. */
    char *write_cursor = text; /* Next output position inside same buffer. */
    int previous_was_space = 0;

    /* Input is guaranteed to be a valid writable C string.
     * Invariant: write_cursor <= read_cursor, so a write never destroys
     * a character that the read cursor has not inspected.
     */
    while (*read_cursor != '\0') {
        const char current = *read_cursor;
        const int is_space = (current == ' ');

        if (!(is_space && previous_was_space)) {
            *write_cursor = current; /* Keep all nonrepeated characters. */
            ++write_cursor;
        }
        previous_was_space = is_space;
        ++read_cursor;
    }

    /* A removed run shortens the string; the old '\0' may be too far away.
     * Explicitly terminate the new, possibly shorter, string.
     */
    *write_cursor = '\0';
}
