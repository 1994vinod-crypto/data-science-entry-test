def swap(x, y):
    """
    Task 1
    - Create a function that would swap the value of x and y using only x and y as variables.
    - x and y must be numeric.
    - Return -1 if x and y is not numeric, and
    - print the swapped values if both x and y are numeric.
    """
    return


    # Check if BOTH x and y are numeric
    if not isinstance(x, (int, float)) or not isinstance(y, (int, float)):
        return -1

    # Swap using tuple unpacking
    x, y = y, x

    # Print swapped values as required
    print(x, y)

    # Return swapped values
    return x, y

# Task 2
# Invoke the function "swap" using the following scenarios:
# - "Apple", 10
# - 9, 17

# Task 2: Invoke the function with given scenarios
print(swap("Apple", 10))  # Expected: -1 (invalid input)
print(swap(9, 17))        # Expected printed output: "17 9", returned: (17, 9)
