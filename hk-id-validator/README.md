# HK ID Check Digit Validator

A small Python project done for fun — it validates Hong Kong ID card numbers using their modulus-11 check digit.

The script reads a file of ID numbers, prints every invalid one, and reports the total count.

## How the check digit works

For an ID like `A123456(3)`:

1. The prefix letter is converted to a number (A=1, B=2, …) and multiplied by weight 8
2. The six digits are multiplied by weights 7, 6, 5, 4, 3, 2
3. The check character in brackets is added with weight 1 (`A` counts as 10)
4. The ID is valid if the total sum is divisible by 11

## Run it

```bash
python hk-id.py
```

`data1.txt` and `data2.txt` are **synthetic test data** (instructor-provided fake IDs — no real ID numbers anywhere in this repo).

Credit: based on a check-digit walkthrough by [miteen.hk](https://www.youtube.com/watch?v=fg-qVdR2vvc).
