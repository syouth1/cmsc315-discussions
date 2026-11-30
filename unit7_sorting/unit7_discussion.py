
"""
===========================================================
UNIT 7 DISCUSSION: SORTING ALGORITHMS (BUBBLE SORT VS MERGE SORT)
===========================================================

STUDENT INSTRUCTIONS:

This project explores two fundamental sorting algorithms:
- Bubble Sort (iterative, comparison-based)
- Merge Sort (recursive, divide-and-conquer)

Your goal is to demonstrate both your coding ability and your
understanding of algorithm efficiency and behavior.
"""


def bubble_sort(lst):
    """
    TODO (Student):
    Implement Bubble Sort.

    Requirements:
    - Create a copy of the original list.
    - Compare adjacent elements.
    - Swap elements when they are out of order.
    - Continue until the list is sorted.
    - Return the sorted list.
    - Add meaningful comments.

    """
    # Create a copy so the original list remains unchanged.
    sorted_list = lst.copy()

    # Compare adjacent elements and move larger values toward the end.
    for i in range(len(sorted_list)):
        swapped = False

        for j in range(len(sorted_list) - i - 1):
            # Swap adjacent elements if they are out of order.
            if sorted_list[j] > sorted_list[j + 1]:
                sorted_list[j], sorted_list[j + 1] = sorted_list[j + 1], sorted_list[j]
                swapped = True

        # Stop early if no swaps occurred during the pass.
        if not swapped:
            break

    return sorted_list


def merge_sort(lst):
    """
    TODO (Student):
    Implement Merge Sort.

    Requirements:
    - Use recursion.
    - Divide the list into smaller halves.
    - Sort each half recursively.
    - Merge the sorted halves together.
    - Return the sorted list.
    - Add meaningful comments.

    """
    # A list containing zero or one element is already sorted.
    if len(lst) <= 1:
        return lst.copy()

    # Divide the list into two smaller halves.
    middle = len(lst) // 2
    left_half = lst[:middle]
    right_half = lst[middle:]

    # Recursively sort both halves.
    sorted_left = merge_sort(left_half)
    sorted_right = merge_sort(right_half)

    # Combine both sorted halves into one sorted list.
    return merge(sorted_left, sorted_right)


def merge(left, right):
    """
    TODO (Student):
    Implement the merge step used by Merge Sort.

    Requirements:
    - Compare values from the left and right lists.
    - Build a new sorted result list.
    - Append any remaining values.
    - Return the merged sorted list.
    - Add meaningful comments.
    """
    merged_list = []
    left_index = 0
    right_index = 0

    # Compare the first available values from both lists.
    while left_index < len(left) and right_index < len(right):
        if left[left_index] <= right[right_index]:
            # Select the left value first to maintain stability.
            merged_list.append(left[left_index])
            left_index += 1
        else:
            merged_list.append(right[right_index])
            right_index += 1

    # Append any remaining values from either list.
    merged_list.extend(left[left_index:])
    merged_list.extend(right[right_index:])

    return merged_list


def main():
    print("=== UNIT 7: SORTING ALGORITHMS ===")

    # ===============================
    # TODO (Student): DATASET #1
    # ===============================
    #
    # Requirements:
    # 1. Create an unsorted list containing at least 7 values.
    # 2. Display the original list.
    # 3. Sort the list using Bubble Sort.
    # 4. Sort the same list using Merge Sort.
    # 5. Clearly label and display all results.

    print("\n=== DATASET #1 ===")

    # Create the first unsorted dataset.
    dataset1 = [45, 12, 89, 23, 5, 67, 34, 10]

    print("Original List:", dataset1)

    # Sort the dataset using both algorithms.
    bubble_result1 = bubble_sort(dataset1)
    merge_result1 = merge_sort(dataset1)

    print("Bubble Sort Result:", bubble_result1)
    print("Merge Sort Result:", merge_result1)

    # ===============================
    # TODO (Student): DATASET #2
    # ===============================
    #
    # Requirements:
    # 1. Create a second dataset.
    # 2. Use different values than Dataset #1.
    # 3. Sort using both algorithms.
    # 4. Compare the results.

    print("\n=== DATASET #2 ===")

    # Create a second dataset with different values.
    dataset2 = [91, 42, 76, 18, 63, 29, 84, 7]

    print("Original List:", dataset2)

    # Sort the second dataset using both algorithms.
    bubble_result2 = bubble_sort(dataset2)
    merge_result2 = merge_sort(dataset2)

    print("Bubble Sort Result:", bubble_result2)
    print("Merge Sort Result:", merge_result2)

    # Compare the results to confirm both algorithms agree.
    print("Do both algorithms produce the same result?",
          bubble_result2 == merge_result2)

    # ===============================
    # TODO (Student): EDGE CASES
    # ===============================
    #
    # Demonstrate at least two edge cases.
    #
    # Example ideas:
    # - Empty list
    # - Already sorted list
    # - Reverse-sorted list
    # - List with duplicate values
    # - Single-element list
    #
    # Explain what happens in each case.

    print("\n=== EDGE CASE TESTS ===")

    # Test an empty list. Both algorithms should return an empty list.
    empty_list = []
    print("\nEmpty List:", empty_list)
    print("Bubble Sort:", bubble_sort(empty_list))
    print("Merge Sort:", merge_sort(empty_list))

    # Test an already sorted list. Both algorithms should preserve its order.
    sorted_list = [10, 20, 30, 40, 50]
    print("\nAlready Sorted List:", sorted_list)
    print("Bubble Sort:", bubble_sort(sorted_list))
    print("Merge Sort:", merge_sort(sorted_list))

    # Test a list containing duplicate values.
    duplicate_list = [5, 2, 8, 2, 5, 1]
    print("\nList with Duplicate Values:", duplicate_list)
    print("Bubble Sort:", bubble_sort(duplicate_list))
    print("Merge Sort:", merge_sort(duplicate_list))

    # Test a reverse-sorted list.
    reverse_list = [9, 7, 5, 3, 1]
    print("\nReverse-Sorted List:", reverse_list)
    print("Bubble Sort:", bubble_sort(reverse_list))
    print("Merge Sort:", merge_sort(reverse_list))


if __name__ == "__main__":
    main()
