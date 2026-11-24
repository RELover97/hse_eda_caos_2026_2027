#include <assert.h>
#include <stdbool.h>
#include <stdio.h>
#include <stdlib.h>

typedef struct Node {
    int value;
    struct Node *prev;
    struct Node *next;
} Node;

typedef struct {
    Node *head;
    Node *tail;
} List;

static bool push_back(List *list, int value)
{
    Node *node = malloc(sizeof *node);
    if (node == NULL) return false;
    *node = (Node){.value = value, .prev = list->tail, .next = NULL};
    if (list->tail != NULL) {
        list->tail->next = node;
    } else {
        list->head = node; // Первый узел одновременно начало и конец.
    }
    list->tail = node;
    return true;
}

// Предусловие: node != NULL и node принадлежит этому списку.
static void erase(List *list, Node *node)
{
    if (node->prev != NULL) {
        node->prev->next = node->next;
    } else {
        list->head = node->next; // Удаляется первый узел.
    }
    if (node->next != NULL) {
        node->next->prev = node->prev;
    } else {
        list->tail = node->prev; // Удаляется последний узел.
    }
    free(node); // Обе связи восстановлены, больше node не нужен.
}

static void clear(List *list)
{
    while (list->head != NULL) erase(list, list->head);
}

static void print_reverse(const List *list)
{
    for (const Node *p = list->tail; p != NULL; p = p->prev) {
        printf("%d ", p->value);
    }
    puts("END");
}

int main(void)
{
    List list = {0};
    if (!push_back(&list, 10) || !push_back(&list, 20) || !push_back(&list, 30)) {
        clear(&list);
        return 1;
    }
    assert(list.head->prev == NULL && list.tail->next == NULL);
    print_reverse(&list);
    erase(&list, list.head->next); // Удаляем средний узел 20.
    assert(list.head->next == list.tail && list.tail->prev == list.head);
    print_reverse(&list);
    erase(&list, list.tail); // Удаляем конец.
    assert(list.head == list.tail && list.head->next == NULL);
    erase(&list, list.head); // Удаляем единственный оставшийся узел.
    assert(list.head == NULL && list.tail == NULL);
    if (!push_back(&list, 1) || !push_back(&list, 2)) {
        clear(&list);
        return 1;
    }
    erase(&list, list.head); // Удаление начала непустого списка.
    assert(list.head == list.tail && list.head->prev == NULL);
    clear(&list);
    clear(&list);
    assert(list.head == NULL && list.tail == NULL);
    puts("middle, head, tail, single, empty: OK");
    return 0;
}
