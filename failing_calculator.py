from typing import Iterable


def average_ratios(numbers: Iterable[float]) -> float:
    """Compute the average of 100 / n for non-zero n in `numbers`.

    Zero values are skipped to avoid ZeroDivisionError. If there are
    no non-zero values, the function returns 0.0.
    """
    non_zero = [n for n in numbers if n != 0]
    if not non_zero:
        # No valid inputs to compute; return 0.0 (safe fallback).
        print("No non-zero inputs; returning 0.0")
        return 0.0

    total = 0.0
    for n in non_zero:
        total += 100.0 / float(n)

    return total / len(non_zero)


if __name__ == "__main__":
    # Example run used for quick testing.
    print(average_ratios([10, 5, 0]))
