# Unit 6 Discussion: Dictionaries as Hash Tables

## Overview

This assignment uses Python dictionaries to demonstrate hash table behavior.

## Learning Objectives

- Insert key-value pairs
- Retrieve values efficiently
- Update existing values
- Remove entries
- Understand hashing concepts

## Requirements

1. Create and populate a dictionary.
2. Demonstrate lookup operations.
3. Demonstrate update operations.
4. Demonstrate delete operations.
5. Test edge cases.
6. Create a real-world scenario.

## Discussion Board Reflection

After completing the programming assignment, add this reflection to your initial discussion post in LEO.

Your reflection should be approximately 150–200 words and address the following questions:

1. What concepts or skills did you learn while completing this assignment?
2. What challenges did you encounter, and how did you overcome them?
3. Explain how hash tables behave, what collisions are, and how hash tables can improve efficiency.

Implementation

1. Creating the Hash Table
I constructed an empty Python dictionary and named it network_devices. After that, I included five devices along with their respective IP addresses. The device hostnames are the keys in this dictionary and the IP addresses are used as values.

2. Lookup
To retrieve R1's and SW1's IP addresses, I utilized their hostnames in the dictionary. This proved that dictionaries enable efficient lookups with an average time complexity of O(1).

3. Update
Next, I modified R1's IP address from 192.168.1.1 to 192.168.1.100. Adding a new value to an existing key entails replacing the old value.

4. Delete
With the help of the del command, I removed SW2 from the dictionary. I showed what was recorded in the dictionary before and after this deletion.

5. Edge Case Testing
I tested three edge cases: searching for a non-existing device, removing a non-existent device, and looking up an empty dictionary. I employed get() and pop() to avoid errors arising from missing keys.

Real-World Implications
This project illustrated the potential use of hash tables for the organization of inventories of network devices. The network administrator will be able to find the IP address of a router, switch, or firewall by its hostname efficiently.

Steps to Run the Code

1.	Make sure Python 3 is installed.
2.	Open the project in IntelliJ.
3.	Navigate to the unit 6_hash_tables folder.
4.	Run the following command:

python3 unit6_hash_tables.py

Results

The application has added five devices into the network, fetched the current IP addresses, changed the IP address of router R1, and removed the switch SW2. Besides that, three extreme cases under the review did not reveal any errors, confirming the reliability of the program.

Conclusion

This task made it clear to me how Python dictionaries operate based on the functioning of hash tables. I realized the basic functions of dictionaries and how to manage the situation of a missing key. I also got to know that collisions happen when the hash value of two or more different keys is the same, which affects the speed of searching.

