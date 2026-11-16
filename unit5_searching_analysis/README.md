# Unit 5 Discussion: Search Algorithms

## Overview

This assignment compares linear search and binary search.

## Learning Objectives

- Implement linear search
- Implement binary search
- Compare performance
- Analyze algorithm efficiency

## Requirements

1. Test both algorithms on a small dataset.
2. Test both algorithms on a large dataset.
3. Demonstrate edge cases.
4. Analyze performance.
5. Create a real-world search scenario.


## Discussion Board Reflection

After completing the programming assignment, add this reflection to your initial discussion post in LEO.

Your reflection should be approximately 150–200 words and address the following questions:

1. What concepts or skills did you learn while completing this assignment?
2. What challenges did you encounter, and how did you overcome them?
3. Explain when to use linear versus binary search, including tradeoffs in real-world scenarios.

Introduction

In this project, Python functions were used to carry out two searching algorithms:  the linear search and the binary search algorithms. I tested both algorithms on small and large sorted lists and noted the performance of both algorithms when searching for some values. Moreover, I carried out several tests and checked how both algorithms performed when searching for values that do exist or do not exist in the list as well as an empty list and boundary values. Furthermore, comparisons on time complexity were made and the effect of the organization of the data was also considered in this project.

Implementation 

1. Linear Search

I wrote the linear_search() function that finds the target value in a given list. The function goes through the items of the list from the first item to the last one to find the target value. If found, the function returns the index of the target otherwise it returns -1. Linear search works on O(n) time complexity as it goes through all the items of the list.

2. Binary Search

To find a desired value in an already sorted array, I have devised the binary_search() function. Its operation is based on calculating the left, right, and middle variables. As a result, the left element of the array is compared with the target and one-half of the remaining search space is discarded at each iteration of the function execution. In case of locating the required value, its index is returned, while -1 is returned if the number is not found. Due to the binary search being able to discard half of the searching space each time, it has O(log n) complexity.

3. Dataset Testing

I prepared a small test sample with 7 numbers and a bigger dataset sample with 10,000 records. Each search algorithm was tested using the values that were either present in the dataset or not. Thus, the algorithms demonstrated the correctness of their results for present values and for absent ones. The efficiency of the binary search algorithm is illustrated by the bigger dataset on which it has shown the significance of binary search while working with huge and sorted datasets.

4. Edge Case Testing

Multiple tests were performed to cover possible edge cases, like searching an empty list, searching a one-item list and searching for the first and last items in a data set. In all cases, both algorithms produced -1 when searching the empty list. When the single-item list has 50 as its single item however, both algorithms produced index 0 as the result. Edge tests also received confirmations that both algorithms found both the first and last items.

5. Real World Application

The project has shown how searching algorithms can be used in real life and everyday scenarios such as searching through contacts in a cellphone. Linear search looks for the item one by one while binary search is considerably faster due to the data already being sorted.

Steps to Run the Code

1. Make sure Python 3 is installed on your computer.
2. Open the terminal in the folder containing the Python file.
3. Execute the command:

   ‘python3 unit5_discussion.py’

Results

The program was employed to evaluate linear as well as binary search methods. The procedure of testing a smaller sample set proved that searching for the number 20 resulted in getting index 3 whereas when number 22 was searched for, index -1 was returned. Testing on the larger sample set of 10,000 numbers also unveiled the fact that both methods managed to find number 9876 at index 9875. However, number 10001 resulted in index -1 when searched for as it was not present among the numbers searched for. Edge case testing also provided expected results in case of empty lists, single-element lists, and edge values. Thus, it could be concluded that while both methods produced correct results, binary search is more effective in case of larger sorted sample sets of numbers.

Conclusion

The project showed how linear and binary search algorithms can be used to find information in Python. I got a clearer idea of how both algorithms work, as well as how they differ in terms of their time complexities. Linear search is good for small collections or collections that are not sorted in any way since the search does not depend on the order of the data. Binary search is better for larger sets since it reduces the search area by half after each round in the search. Still, binary search requires that the data should be pre-sorted. Overall, I learned that the choice of a search algorithm will depend on the size of the searched data and the organization of the collection.
