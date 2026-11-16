
"""\
\====================================================\
UNIT 6 DISCUSSION: Python Dictionaries as Hash Tables\
\====================================================\
\
INSTRUCTIONS:\
In this activity, you will work with Python dictionaries\
to simulate the behavior of a hash table.\
\
You will modify the provided starter code to demonstrate\
common operations and explain key concepts.\
\
Follow all TODO prompts in the code and ensure your output\
clearly communicates what your program is doing at each step.\
\
\----------------------------------------------------\
"""


def main():
    print("=== UNIT 6: DICTIONARIES AS HASH TABLES ===")

    # ===============================
    # TODO (Student): CREATE A HASH TABLE
    # ===============================
    #
    # Requirements:
    # 1. Create an empty dictionary.
    # 2. Add at least 5 key-value pairs.
    # 3. Add comments explaining how a dictionary
    #    behaves like a hash table.
    # 4. Display the contents of the dictionary.

    print("\n=== INSERT OPERATIONS ===")
    print("TODO: Create a dictionary and add multiple key-value pairs.")

    # Create an empty dictionary to store network devices.
    # Python dictionaries use hash functions to organize keys,
    # allowing values to be retrieved efficiently using their keys.
    network_devices = {}

    # Insert five network devices with their IP addresses.
    network_devices["R1"] = "192.168.1.1"
    network_devices["R2"] = "192.168.1.2"
    network_devices["SW1"] = "192.168.1.10"
    network_devices["SW2"] = "192.168.1.11"
    network_devices["FW1"] = "192.168.1.254"

    # Display all devices currently stored in the dictionary.
    print("Network devices after insertion:")
    print(network_devices)

    # ===============================
    # TODO (Student): LOOKUP OPERATIONS
    # ===============================
    #
    # Requirements:
    # 1. Retrieve at least two existing keys.
    # 2. Clearly display the lookup results.
    # 3. Add meaningful comments to explain how the lookup works.

    print("\n=== LOOKUP OPERATIONS ===")
    print("TODO: Demonstrate successful key lookups.")

    # Retrieve device IP addresses using their hostnames.
    # The dictionary uses the hostname as a key to find its value.
    # This typically takes O(1) average time.
    print("IP address of R1:", network_devices["R1"])
    print("IP address of SW1:", network_devices["SW1"])

    # ===============================
    # TODO (Student): UPDATE OPERATIONS
    # ===============================
    #
    # Requirements:
    # 1. Update the value associated with an existing key.
    # 2. Display the dictionary before and after the update.
    # 3. Use comments to explain what happens when an existing key is assigned
    #    a new value.

    print("\n=== UPDATE OPERATIONS ===")
    print("TODO: Demonstrate updating an existing key.")

    # Display the dictionary before updating a device.
    print("Before update:")
    print(network_devices)

    # Assigning a new value to an existing key replaces its old value.
    # The dictionary does not create a duplicate key.
    network_devices["R1"] = "192.168.1.100"

    # Display the dictionary after updating R1.
    print("After update:")
    print(network_devices)

    # ===============================
    # TODO (Student): DELETE OPERATIONS
    # ===============================
    #
    # Requirements:
    # 1. Delete at least one key-value pair.
    # 2. Display the dictionary before and after deletion.
    # 3. Use comments to explain what happens when a key is removed.

    print("\n=== DELETE OPERATIONS ===")
    print("TODO: Demonstrate deleting a key-value pair.")

    # Display the dictionary before deleting a device.
    print("Before deletion:")
    print(network_devices)

    # Remove SW2 and its associated IP address from the dictionary.
    # Once removed, the key can no longer be used to retrieve its value.
    del network_devices["SW2"]

    # Display the dictionary after deletion.
    print("After deletion:")
    print(network_devices)

    # ===============================
    # TODO (Student): EDGE CASES
    # ===============================
    #
    # Demonstrate at least two edge cases.
    #
    # Example ideas:
    # - Lookup a missing key
    # - Delete a missing key safely
    # - Update a missing key
    # - Use an empty dictionary
    #
    # Explain what happens in each case.

    print("\n=== EDGE CASES ===")
    print("TODO: Demonstrate and explain edge cases.")

    # Edge Case 1: Attempt to look up a device that does not exist.
    # Using get() safely returns None instead of raising a KeyError.
    missing_device = network_devices.get("R3")

    print("Looking up missing device R3:")
    print(missing_device)

    # Edge Case 2: Attempt to delete a device that does not exist.
    # Using pop() with a default value prevents a KeyError.
    deleted_device = network_devices.pop("SW3", None)

    print("Attempting to delete missing device SW3:")
    print("Deleted device:", deleted_device)

    # Edge Case 3: Attempt to retrieve information from an empty dictionary.
    # An empty dictionary contains no key-value pairs.
    empty_inventory = {}

    print("Looking up a device in an empty dictionary:")
    print(empty_inventory.get("R1"))

    print("Final network device inventory:")
    print(network_devices)


if __name__ == "__main__":
    main()
