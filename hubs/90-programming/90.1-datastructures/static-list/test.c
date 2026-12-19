#include "src/static-list.h"
#include <assert.h>

int main(void) {
  List *list = initializeList();
  assert(list && isEmpty(list));
  for (int i = 1; i < SIZE; ++i)
    insertEnd(list, (Person){.id = i});
  insertStart(list, (Person){.id = 0});
  assert(isFull(list));
  Person result = {.id = -1};
  searchByPosition(list, 1, &result);
  assert(result.id == 0);
  searchByPosition(list, SIZE, &result);
  assert(result.id == SIZE - 1);
  removeStart(list);
  removeEnd(list);
  assert(size(list) == SIZE - 2);
  searchByPosition(list, 1, &result);
  assert(result.id == 1);
  destroy(list);
}
