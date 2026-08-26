# Tower of Hanoi

The classic recursion puzzle: move a stack of differently-sized disks from one peg to another, one disk at a time, never placing a larger disk on a smaller one.

The recursive insight: moving *n* disks = move the top *n−1* out of the way, move the biggest disk, then move the *n−1* back on top. That gives the recurrence `M(n) = 2·M(n−1) + 1`, which solves to **2ⁿ − 1 minimum moves**.

## Run it

```bash
python "Tower of Hanoi.py"
```

Enter a number of disks and it prints the full move sequence plus the minimum-move count.

Credit: based on *Discrete Math for Computer Science — Algorithms & Recursion* by Dr. Kenneth Wai-Ting Leung (HKUST).
