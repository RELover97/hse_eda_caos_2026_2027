#include "sat_sub.h"

uint32_t sat_sub(uint32_t first, uint32_t second)
{
    /* Check BEFORE subtracting: unsigned subtraction itself is defined,
     * but would produce the wrong value for saturation on underflow.
     * No 64-bit intermediate and no width-dependent numeric literal.
     */
    if (first < second) {
        return 0U;
    }
    return first - second;
}
