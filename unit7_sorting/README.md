# Unit 7 Discussion: Sorting Algorithms

## Overview

This assignment compares Bubble Sort and Merge Sort.

## Learning Objectives

- Implement Bubble Sort
- Implement Merge Sort
- Understand divide-and-conquer
- Compare algorithm efficiency

## Requirements

1. Test Bubble Sort and Merge Sort.
2. Use multiple datasets.
3. Demonstrate edge cases.
4. Analyze performance.
5. Create a real-world sorting example.

## Discussion Board Reflection

After completing the programming assignment, add this reflection to your initial discussion post in LEO.

Your reflection should be approximately 150–200 words and address the following questions:

1. What concepts or skills did you learn while completing this assignment?
2. What challenges did you encounter, and how did you overcome them?
3. Compare and constrast each sorting algorithm based on efficiency differences, tradeoffs made, and when to each.


Implementation

1. Bubble Sort

I have created the Bubble Sort algorithm using nested loops for the comparison of adjacent elements. I made swaps whenever the values were not in order and also copied the original list so that it would remain unmodified. I have also incorporated an early stop if during a pass there were no swaps made.

2. Merge Sort

Merge Sort was implemented by employing recursive function calls for the divide-and-conquer approach, where the entire list was split recursively into smaller halves until each of the lists contains only one element or less.

3. Merge Function

I developed an exclusive merge function for merging two sorted lists. The function looked at elements from the list and added the smaller value to a new list that acted as an empty result. After the two lists had elements to compare, the function simply appended the remaining elements to this empty list. I employed a less-than-or-equal comparison to keep the order of duplicated numbers intact.

4. Testing of Datasets

I generated two separate random, unsorted datasets having eight numbers. I ran both on Bubble Sort and Merge Sort to sort them.

5. Edge Case Testing

I tested four edge cases to evaluate how both algorithms handled different inputs:

- Empty list: Both algorithms returned an empty list without producing an error.
- Already sorted list: Both algorithms returned the values in their original order.
- Duplicate values: Both algorithms correctly sorted the values while preserving duplicates.
- Reverse-sorted list: Both algorithms successfully rearranged the values into ascending order.


Real-World Implications

This project revealed how sorting algorithms could be useful to a streaming platform's recommendation system. For instance, Merge Sort could be used to organize hundreds, or millions of movies, or television series, depending on the ratings, their popularity, and user preferences. With a time complexity of O(n log n), Merge Sort is far more efficient than Bubble Sort when it comes to handling a large number of elements in a dataset. Both the algorithms have the capability to maintain stability and the original sequence of the duplicate elements. In addition, Merge Sort is ideal for parallel processing.


Steps to Run the Code

1. Make sure Python 3 is installed.
2. Open the project in IntelliJ.
3. Navigate to the unit7_sorting folder.
4. Open the Python starter file.
5. Run the following command, using the actual Python filename:

python3 unit7_discussion.py


Results

The application successfully executed Bubble and Merge Sort on two different data sets, and both sorts resulted in the same sorted outcomes. Four edge cases were tested as well including an empty data set, a sorted data set, a data set with duplicates and a data set sorted in descending order. Both sorts executed these test cases without any error.


Conclusion

This project was useful to understanding Bubble and Merge sorts in order to learn the differences between them. I have found it interesting to learn about the mechanism of Bubble sort where it relies on comparing and swapping data elements while, in case of merge sort, relies on recursion and dividing the data in two and working on both sides separately. As the complexity factor for Bubble sort is O(n²), and for merge sort it is O(n log n), I have learned that the latter is more efficient in sorting large amounts of data. Bubble Sort performs fine for small or almost sorted data sets, but it is definitely not an optimal choice for anything beyond that.
