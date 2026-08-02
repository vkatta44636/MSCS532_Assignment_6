import random

# Randomized Quickselect
def randomized_quickselect(arr, k):
    """
    Returns the kth smallest element.
    k is 1-based (k = 1 returns the smallest element).
    """

    # Once the array has only one element left, that element
    # must be the answer because there are no other candidates.
    if len(arr) == 1:
        return arr[0]

    # A random pivot helps avoid consistently poor partitions.
    # Although one partition may occasionally be unbalanced,
    # choosing the pivot randomly makes the average running time O(n).
    pivot = random.choice(arr)

    # Instead of sorting the whole array, divide it into three groups.
    # This tells us where the pivot would appear in sorted order and
    # allows us to ignore the partitions that cannot contain the answer.
    left = [x for x in arr if x < pivot]
    equal = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]

    # If k falls within the left partition, the desired element
    # must also be there. Everything else can safely be ignored.
    if k <= len(left):
        return randomized_quickselect(left, k)

    # If k falls inside the range occupied by the pivot values,
    # then the pivot itself is the kth smallest element.
    elif k <= len(left) + len(equal):
        return pivot

    # Otherwise, the answer lies in the right partition.
    # Adjust k because the left partition and all pivot values
    # are skipped before continuing the search.
    else:
        return randomized_quickselect(
            right,
            k - len(left) - len(equal)
        )

# Median of Medians (Deterministic Selection)
def median_of_medians(arr):

    # Small arrays can be sorted directly since the cost is minimal.
    # Their middle element is the true median.
    if len(arr) <= 5:
        return sorted(arr)[len(arr)//2]

    # Divide the array into groups of five elements.
    # Groups of five guarantee that enough elements are discarded
    # during each recursive step, leading to worst-case O(n) time.
    groups = [
        arr[i:i+5]
        for i in range(0, len(arr), 5)
    ]

    # Find the median of each small group.
    # These medians summarize the distribution of the original array
    # without requiring a complete sort.
    medians = [
        sorted(group)[len(group)//2]
        for group in groups
    ]

    # Recursively finding the median of these medians produces
    # a pivot that is guaranteed to be reasonably balanced,
    # preventing extremely uneven partitions.
    return median_of_medians(medians)

def deterministic_select(arr, k):
    """
    Returns the kth smallest element.
    k is 1-based.
    """

    # When only one element remains, it must be the answer.
    if len(arr) == 1:
        return arr[0]

    # Unlike Quickselect, the pivot is chosen deterministically.
    # This guarantees balanced enough partitions to achieve
    # linear running time even in the worst case.
    pivot = median_of_medians(arr)

    # Partition the array relative to the selected pivot.
    # After partitioning, only one section can possibly contain
    # the kth smallest element.
    left = [x for x in arr if x < pivot]
    equal = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]

    # Search only the partition that contains the desired order statistic.
    if k <= len(left):
        return deterministic_select(left, k)

    # If k falls within the pivot range, the pivot is the answer.
    elif k <= len(left) + len(equal):
        return pivot

    # Otherwise continue searching in the right partition,
    # adjusting k to account for the discarded elements.
    else:
        return deterministic_select(
            right,
            k - len(left) - len(equal)
        )

if __name__ == "__main__":

    # Example input containing distinct and duplicate values.
    arr = [12, 3, 5, 7, 19, 1, 15, 10, 3, 8]

    # Find the 4th smallest element.
    k = 4

    print("Array:", arr)
    print()

    print("Randomized Quickselect")
    print(f"{k}th smallest element:",
          randomized_quickselect(arr.copy(), k))

    print()

    print("Deterministic Selection")
    print(f"{k}th smallest element:",
          deterministic_select(arr.copy(), k))