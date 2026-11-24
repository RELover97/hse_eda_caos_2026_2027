#include <assert.h>
#include <stdbool.h>
#include <stdio.h>
#include <stdlib.h>

typedef struct Node {
    int value;
    struct Node *next; // Адрес следующего узла или NULL в конце.
} Node;

// head — адрес переменной, в которой хранится начало списка.
// При отказе malloc исходный список не меняется.
static bool push_front(Node **head, int value)
{
    Node *node = malloc(sizeof *node);
    if (node == NULL) {
        return false;
    }
    node->value = value;
    node->next = *head; // Сохраняем связь со старым первым узлом.
    *head = node;       // Теперь новый узел первый.
    return true;
}

// Удаляем первый узел; результат записываем по out (если не NULL).
static bool pop_front(Node **head, int *out)
{
    if (*head == NULL) {
        return false;
    }
    Node *old = *head;
    if (out != NULL) {
        *out = old->value;
    }
    *head = old->next; // Сначала сохраняем следующий адрес.
    free(old);         // После free читать old->next уже нельзя.
    return true;
}

static void print_list(const Node *head)
{
    for (const Node *cur = head; cur != NULL; cur = cur->next) {
        printf("%d -> ", cur->value);
    }
    puts("NULL");
}

static void clear(Node **head)
{
    while (pop_front(head, NULL)) {
        // pop_front освобождает очередной узел и обновляет head.
    }
}

int main(void)
{
    Node *head = NULL;
    // Вставляем в начало, поэтому порядок будет обратным.
    for (int value = 30; value >= 10; value -= 10) {
        if (!push_front(&head, value)) {
            clear(&head);
            return 1;
        }
    }
    print_list(head);
    assert(head != NULL && head->value == 10);
    int removed = 0;
    bool ok = pop_front(&head, &removed);
    assert(ok && removed == 10);
    print_list(head);
    clear(&head);
    assert(head == NULL);
    ok = pop_front(&head, &removed);
    assert(!ok && removed == 10); // При отказе результат не меняется.
    clear(&head); // Пустой список тоже корректно очищается.
    // Особый случай: удаление единственного узла.
    if (!push_front(&head, 7)) {
        return 1;
    }
    ok = pop_front(&head, &removed);
    assert(ok && removed == 7 && head == NULL);
    puts("empty and single-node cases: OK");
    return 0;
}
