"""\
\=====================================================\
UNIT 5 DISCUSSION: SEARCH ALGORITHMS (LINEAR vs BINARY)\
\=====================================================\
\
INSTRUCTIONS:\
In this assignment, you will implement and analyze two\
fundamental search algorithms: linear search and binary search.\
\
You will demonstrate your understanding by modifying the\
provided code, running experiments on different dataset sizes,\
and clearly explaining your results through code comments\
and program output.\
"""


def linear_search(lst, target):
    """
    TODO (Student):
    Implement a linear search algorithm.

    Requirements:
    - Search the list from beginning to end.
    - Return the index if the target is found.
    - Return -1 if the target is not found.
    - Add comments explaining why linear search
      has O(n) time complexity.
    """
    # Check each item in the list until the target is found.
    for index in range(len(lst)):
        if lst[index] == target:
            return index

    # Return -1 if the target was not found.
    # Linear search has O(n) time complexity because
    # it may need to examine every item in the list.
    return -1


def binary_search(lst, target):
    """
    TODO (Student):
    Implement a binary search algorithm.

    Requirements:
    - Assume the list is already sorted.
    - Repeatedly reduce the search space by half.
    - Return the index if the target is found.
    - Return -1 if the target is not found.
    - Add comments explaining how each iteration
      reduces the search space.
    """
    left = 0
    right = len(lst) - 1

    # Continue searching while there are items remaining.
    while left <= right:
        # Find the middle position of the current search area.
        middle = (left + right) // 2

        if lst[middle] == target:
            return middle

        elif lst[middle] < target:
            # Target must be in the right half.
            # Eliminate the middle item and everything to its left.
            left = middle + 1

        else:
            # Target must be in the left half.
            # Eliminate the middle item and everything to its right.
            right = middle - 1

        # Each iteration eliminates approximately half
        # of the remaining items, giving binary search
        # O(log n) time complexity.

    # Return -1 if the target was not found.
    return -1


def main():
    print("=== UNIT 5: SEARCH ALGORITHMS ===")

    # ===============================
    # TODO (Student): SMALL DATASET
    # ===============================
    #
    # Requirements:
    # 1. Create a small sorted dataset.
    # 2. Test both linear search and binary search.
    # 3. Search for:
    #    - a value that exists
    #    - a value that does not exist
    # 4. Use comments to clearly explain the results.

    print("\n=== SMALL DATASET TEST ===")

    # Create a small sorted dataset of numbers.
    small_data = [5, 10, 15, 20, 25, 30, 35]

    # Test a value that exists in the dataset.
    existing_target = 20

    # Test a value that does not exist in the dataset.
    missing_target = 22

    print("Dataset:", small_data)

    print("Searching for existing value:", existing_target)
    print("Linear Search Result:", linear_search(small_data, existing_target))
    print("Binary Search Result:", binary_search(small_data, existing_target))

    print("\nSearching for missing value:", missing_target)
    print("Linear Search Result:", linear_search(small_data, missing_target))
    print("Binary Search Result:", binary_search(small_data, missing_target))

    # Both algorithms return the same results.
    # Binary search can locate values with fewer comparisons
    # because it eliminates half of the remaining search area.


    # ===============================
    # TODO (Student): LARGE DATASET
    # ===============================
    #
    # Requirements:
    # 1. Create a much larger sorted dataset.
    # 2. Test both search algorithms.
    # 3. Compare the results.
    # 4. Use comments to explain why binary search becomes more
    #    efficient as datasets grow larger.

    print("\n=== LARGE DATASET TEST ===")

    # Create a sorted dataset containing 10,000 numbers.
    large_data = list(range(1, 10001))

    large_target = 9876
    missing_large_target = 10001

    print("Dataset contains", len(large_data), "items.")

    # Search for a value that exists.
    print("\nSearching for existing value:", large_target)
    print("Linear Search Result:", linear_search(large_data, large_target))
    print("Binary Search Result:", binary_search(large_data, large_target))

    # Search for a value that does not exist.
    print("\nSearching for missing value:", missing_large_target)
    print("Linear Search Result:", linear_search(large_data, missing_large_target))
    print("Binary Search Result:", binary_search(large_data, missing_large_target))

    # Linear search may examine all 10,000 items when a value
    # is missing or located at the end of the dataset.
    # Binary search eliminates half of the remaining items
    # during each iteration, making it much more efficient
    # when working with large, sorted datasets.


    # ===============================
    # TODO (Student): EDGE CASES
    # ===============================
    #
    # Demonstrate at least two edge cases.
    #
    # Example ideas:
    # - Empty list
    # - Single-element list
    # - Value not present
    # - Value at the first position
    # - Value at the last position
    #
    # Explain what happens in each case.

    print("\n=== EDGE CASE TESTS ===")

    # Edge Case 1: Searching an empty list.
    empty_data = []

    print("\nEdge Case 1: Empty List")
    print("Linear Search:", linear_search(empty_data, 10))
    print("Binary Search:", binary_search(empty_data, 10))

    # Both algorithms return -1 because there are no items to search.

    # Edge Case 2: Searching a list with one item.
    single_data = [50]

    print("\nEdge Case 2: Single-Element List")
    print("Searching for 50:")
    print("Linear Search:", linear_search(single_data, 50))
    print("Binary Search:", binary_search(single_data, 50))

    # Both algorithms return index 0 because the target is found.

    # Edge Case 3: Searching for the first and last values.
    boundary_data = [10, 20, 30, 40, 50]

    print("\nEdge Case 3: Boundary Values")
    print("Searching for first value (10):")
    print("Linear Search:", linear_search(boundary_data, 10))
    print("Binary Search:", binary_search(boundary_data, 10))

    print("Searching for last value (50):")
    print("Linear Search:", linear_search(boundary_data, 50))
    print("Binary Search:", binary_search(boundary_data, 50))

    # Both algorithms correctly locate values at the beginning
    # and end of the list. Binary search can locate the last
    # value without checking every preceding item.

    print("\n=== SEARCH TESTING COMPLETE ===")


if __name__ == "__main__":
    main()
