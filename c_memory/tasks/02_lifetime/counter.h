#ifndef COUNTER_H
#define COUNTER_H

// Объявление: объект определён в counter.c, второй объект не создаётся.
extern int shared;

void count_call(void);

int hidden_count(void);

#endif
