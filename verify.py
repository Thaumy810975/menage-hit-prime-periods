"""Verify the hit polynomials, exact periods, and exceptional congruence."""

from collections import Counter
from itertools import permutations
from math import comb, factorial


def hit(n: int, r: int) -> int:
    total = 0
    for k in range(r, n + 1):
        numerator = 2 * n * comb(2 * n - k, k)
        rooks, remainder = divmod(numerator, 2 * n - k)
        assert remainder == 0
        total += (-1) ** (k - r) * rooks * factorial(n - k) * comb(k, r)
    return total


def signed_hit_mod(n: int, r: int, p: int) -> int:
    # Use two binomial coefficients for the matching count, with no division.
    total = 0
    for j in range(min(n, p - 1) + 1):
        matching = comb(n + j, 2 * j) + comb(n + j - 1, 2 * j)
        total += (-1) ** (j + r) * comb(n - j, r) * matching * factorial(j)
    return total % p


def least_cyclic_period(word: list[int]) -> int:
    size = len(word)
    for step in range(1, size + 1):
        if size % step == 0 and all(x == word[i % step] for i, x in enumerate(word)):
            return step
    raise AssertionError("a nonempty sequence has its length as a cyclic period")


def verify_hit_counts() -> None:
    for n in range(2, 9):
        observed = Counter(
            sum(column == i or column == (i + 1) % n for i, column in enumerate(perm))
            for perm in permutations(range(n))
        )
        assert [hit(n, r) for r in range(n + 1)] == [observed[r] for r in range(n + 1)]
    assert [hit(n, 2) for n in range(1, 10)] == [0, 2, 3, 4, 40, 210, 1477, 11672, 104256]
    assert [hit(n, 3) for n in range(3, 12)] == [2, 8, 20, 152, 994, 7888, 70152, 695760, 7603266]
    print("PASS: OEIS sample values and direct permutation counts through n=8")


def verify_prime_periods() -> None:
    count = 0
    for p in (3, 5, 7, 11, 13, 17):
        h = (p + 1) // 2
        length = p * p
        slope = (-1) ** (h + 1) * factorial(h) % p
        for r in range(p):
            values = [signed_hit_mod(n, r, p) for n in range(1, 2 * length + 1)]
            signed_word = values[:length]
            assert values[length:] == signed_word
            assert least_cyclic_period(signed_word) == length
            unsigned_word = [(-1) ** n * value % p for n, value in enumerate(values, 1)]
            assert least_cyclic_period(unsigned_word) == 2 * length
            for i in range(length):
                n = i + 1
                assert (values[i + 2 * p] - 2 * values[i + p] + values[i]) % p == 0
                if n % p == h - 1:
                    assert (values[i + p] - values[i]) % p == slope
            for n in range(1, 3 * p + 1):
                assert values[n - 1] == (-1) ** n * hit(n, r) % p
            count += 1
    print(f"PASS: least signed and unsigned periods for {count} prime/hit pairs")


def verify_small_primes() -> None:
    for n in range(1, 55):
        assert hit(n, 2) % 2 == int(n % 4 == 3)
    for n in range(3, 55):
        assert hit(n, 3) % 2 == 0
        v, a = divmod(n, 3)
        expected = (v, -(v * v), v * v)[a]
        assert (-1) ** n * hit(n, 3) % 3 == expected % 3
        expression = hit(n, 3) + 2 * hit(n + 3, 3) + hit(n + 6, 3)
        assert (expression % 3 == 0) == (a == 0)
    word = [hit(n, 3) % 3 for n in range(3, 21)]
    assert least_cyclic_period(word) == 18
    print("PASS: small-prime periods and the exact p=3 failure pattern")


if __name__ == "__main__":
    verify_hit_counts()
    verify_prime_periods()
    verify_small_primes()
