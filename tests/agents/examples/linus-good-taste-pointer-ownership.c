#include <stdio.h>
struct node { int v; struct node *next; };
/* indirect pointer: no special case for removing the head */
static void remove_val(struct node **pp, int v) {
    while (*pp) {
        if ((*pp)->v == v) { *pp = (*pp)->next; return; }
        pp = &(*pp)->next;
    }
}
int main(void) {
    struct node c = {3, NULL}, b = {2, &c}, a = {1, &b};
    struct node *head = &a;
    remove_val(&head, 1);                 /* head */
    if (head != &b) return 1;
    remove_val(&head, 3);                 /* tail */
    if (b.next != NULL) return 2;
    remove_val(&head, 9);                 /* absent */
    if (head != &b) return 3;
    puts("OK");
    return 0;
}
