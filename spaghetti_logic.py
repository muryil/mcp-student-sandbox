"""Small utilities for processing numeric data in a clean, modular style.

This module contains small, focused functions:
- compute_total: compute value * rate
- format_total: produce a display string
- log_results: append results to a log file
- process_data: orchestrate the above for an iterable of numbers

The original code printed formatted totals and appended the list to
`log.txt`. This refactor keeps the same behavior but extracts
responsibilities into testable functions and adds type hints and
docstrings.
"""
from typing import Iterable, List

DEFAULT_RATE = 1.15


def compute_total(value: float, rate: float = DEFAULT_RATE) -> float:
    """Return the value multiplied by rate.

    Args:
        value: numeric input value.
        rate: multiplier rate (default 1.15).

    Returns:
        The computed total as a float.
    """
    return float(value) * float(rate)


def format_total(value: float) -> str:
    """Return a human-friendly formatted string for a total.

    Example: format_total(12.345) -> 'Total: 12.35'
    """
    return f"Total: {value:.2f}"


def log_results(results: List[float], filename: str = "log.txt") -> None:
    """Append the results list to the given log file.

    Uses a simple repr/str format to remain compatible with the
    original behaviour.
    """
    with open(filename, "a") as f:
        f.write(str(results) + "\n")


def process_data(data: Iterable[float], rate: float = DEFAULT_RATE, logger_filename: str = "log.txt") -> List[float]:
    """Process an iterable of numeric data.

    For each item in `data` the function computes the total using
    `compute_total`, prints a formatted string (via `format_total`),
    and collects the numeric results. After processing all items, it
    appends the results list to `logger_filename` and returns the
    results list.

    Args:
        data: Iterable of numbers (or values convertible to float).
        rate: Multiplier rate applied to each value.
        logger_filename: File path to append results to.

    Returns:
        List of computed totals.

    Raises:
        ValueError: if any item in `data` cannot be converted to float.
    """
    results: List[float] = []
    for item in data:
        try:
            total = compute_total(item, rate)
        except (TypeError, ValueError) as exc:
            raise ValueError(f"Invalid numeric value: {item!r}") from exc
        print(format_total(total))
        results.append(total)

    log_results(results, filename=logger_filename)
    return results


if __name__ == "__main__":
    # Small example run so this file is usable as a script for quick checks.
    sample = [10, 20.5, 3]
    processed = process_data(sample)
    print("Processed:", processed)
