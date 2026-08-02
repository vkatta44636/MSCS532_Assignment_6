# Assignment 6
## Medians and Order Statistics & Elementary Data Structures

## Requirements

- Python 3.x


## How to Run

### Part 1

Run:

```bash
python part1_selection_algorithms.py
```

This program demonstrates:

- Randomized Quickselect
- Deterministic Selection (Median of Medians)


### Performance Comparison

Run:

```bash
python performance_test.py
```

This compares the execution time of:

- Randomized Quickselect
- Deterministic Selection

using:

- Random arrays
- Sorted arrays
- Reverse sorted arrays

### Part 2

Run:

```bash
python part2_data_structures.py
```

This demonstrates:

- Arrays
- Matrices
- Stack
- Queue
- Singly Linked List

## Time Complexities

### Selection Algorithms

| Algorithm | Best | Average | Worst |
|-----------|---------|-----------|---------|
| Randomized Quickselect | O(n) | O(n) | O(n²) |
| Median of Medians | O(n) | O(n) | O(n) |

### Data Structures

| Data Structure | Insert | Delete | Access |
|---------------|---------|---------|---------|
| Array | O(1) | O(n) | O(1) |
| Stack | O(1) | O(1) | O(1) |
| Queue | O(1) | O(n) | O(1) |
| Linked List | O(n) | O(n) | O(n) |

## Summary

This assignment implements deterministic and randomized selection algorithms along with basic data structures. It also compares their theoretical and practical performance.