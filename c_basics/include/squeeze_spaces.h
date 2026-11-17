#ifndef SEMINAR_SQUEEZE_SPACES_H
#define SEMINAR_SQUEEZE_SPACES_H

/* Replace every nonempty run of ASCII spaces ' ' by exactly one space.
 * The zero-terminated string must live in a writable char array.
 * No allocation is performed; the result starts at the same address.
 */
void squeeze_spaces(char *text);

#endif
