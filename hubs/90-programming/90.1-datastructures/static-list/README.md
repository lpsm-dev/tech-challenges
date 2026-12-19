# Static list in C

A fixed array holds up to 50 people. Compare appending a record with moving the occupied slots one place to the right for a front insertion. The menu uses one-based positions.

```sh
cc -std=c11 src/main.c src/static-list.c -o /tmp/list-demo
/tmp/list-demo
```

## Capacity test

```sh
cc -std=c11 -fsanitize=address,undefined test.c src/static-list.c -o /tmp/list-test
/tmp/list-test
```

The test fills the last slot from the front, checks both ends, then removes two records. Starting the shift at the first unused index would write past the array.

Adapted from `static-list` at `9760d78`. See [LICENSE](LICENSE).
