// Linux-only: ограниченная демонстрация виртуальной и резидентной памяти.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <unistd.h>

static void report(const char *stage)
{
    printf("--- %s ---\n", stage);
    FILE *f = fopen("/proc/self/status", "r");
    if (f == NULL) {
        perror("/proc/self/status");
        return;
    }
    char line[256];
    while (fgets(line, sizeof line, f) != NULL) {
        if (strncmp(line, "VmSize:", 7) == 0 || strncmp(line, "VmRSS:", 6) == 0) {
            fputs(line, stdout);
        }
    }
    fclose(f);
}

int main(void)
{
    const size_t bytes = 16u * 1024u * 1024u; // Не более 16 MiB.
    long page_size = sysconf(_SC_PAGESIZE);
    if (page_size <= 0) return 1;
    report("before malloc");
    unsigned char *p = malloc(bytes);
    if (p == NULL) return 1;
    report("after malloc");
    // volatile предотвращает удаление записей оптимизатором.
    volatile unsigned char *touch = p;
    for (size_t offset = 0; offset < bytes; offset += (size_t)page_size) {
        touch[offset] = 1;
    }
    touch[bytes - 1] = 1;
    report("after touching pages");
    free(p);
    report("after free");
    return 0;
}
