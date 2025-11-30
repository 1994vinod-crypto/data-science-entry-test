def update_dictionary(dct, key, value):
    """
    Task 1
    - Create a function that updates a dictionary (dct) with a new key-value pair.
    - If the key already exists in dct, print the original value, then update its value.
    - Return the updated dictionary.
    """
    return

   # Check if input is a dictionary
    if not isinstance(dct, dict):
        raise TypeError("dct must be a dictionary")

    # If key exists, print the original value
    if key in dct:
        print(f"Original value for key '{key}': {dct[key]}")

    # Update or add the key-value pair
    dct[key] = value

    # Return the updated dictionary
    return dct

# Task 2
# Invoke the function "update_dictionary" using the following scenarios:
# - {}, "name", "Alice"
# - {"age": 25}, "age", 26

print(update_dictionary({}, "name", "Alice"))            # Expected: {'name': 'Alice'}
print(update_dictionary({"age": 25}, "age", 26))         # Expected printed: Original value..., return: {'age': 26}
