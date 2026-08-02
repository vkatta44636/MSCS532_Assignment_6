import random
import time

from part1_selection_algorithms import (
    randomized_quickselect,
    deterministic_select
)


def test_algorithm(name, algorithm, arr):
    """
    Runs a selection algorithm on the same input and measures
    the execution time. A copy of the array is used so that each
    algorithm works with identical data.
    """

    # Record the starting time immediately before the algorithm runs.
    # Using perf_counter() provides a high-resolution timer suitable
    # for measuring short execution times.
    start = time.perf_counter()

    # Find the median element (approximately the middle order statistic).
    # Choosing the same k value for every test makes the comparison fair.
    algorithm(arr.copy(), len(arr) // 2)

    # Record the finishing time after the algorithm completes.
    end = time.perf_counter()

    # The difference between the two timestamps represents the total
    # execution time required by the algorithm.
    print(f"{name}: {(end - start):.6f} seconds")


# Different input sizes are used to observe how the running time
# changes as the amount of data increases.
sizes = [1000, 5000, 10000]

for size in sizes:

    print("=" * 45)
    print(f"Input Size = {size}")
    print("=" * 45)

    # A randomly ordered array represents the average-case scenario
    # that most algorithms are expected to handle in practice.
    random_array = random.sample(range(size * 10), size)

    # Sorting the same values creates an already ordered input.
    # This helps determine whether the algorithms are affected
    # by pre-arranged data.
    sorted_array = sorted(random_array)

    # Reversing the sorted array produces another structured input
    # that is commonly used to test algorithm robustness.
    reverse_array = sorted(random_array, reverse=True)

    print("\nRandom Array")

    test_algorithm(
        "Randomized Quickselect",
        randomized_quickselect,
        random_array
    )

    test_algorithm(
        "Median of Medians",
        deterministic_select,
        random_array
    )

    print("\nSorted Array")

    test_algorithm(
        "Randomized Quickselect",
        randomized_quickselect,
        sorted_array
    )

    test_algorithm(
        "Median of Medians",
        deterministic_select,
        sorted_array
    )

    print("\nReverse Sorted Array")

    test_algorithm(
        "Randomized Quickselect",
        randomized_quickselect,
        reverse_array
    )

    test_algorithm(
        "Median of Medians",
        deterministic_select,
        reverse_array
    )

    # Print a blank line to separate the results of different input sizes,
    # making the output easier to read.
    print()