def find_first_negative(lst):
    """
    Task 1
    - Create a function that finds the first negative number in a list (lst).
    - Return the first negative number if found, otherwise return "No negatives".
    - Use a while loop to implement this.
    """
    return

    # Check if input is a list
    if not isinstance(lst, list):
        raise TypeError("Input must be a list")

    # Initialize index for while loop
    i = 0

    # Loop until the end of the list
    while i < len(lst):
        if isinstance(lst[i], (int, float)):  # Ensure element is numeric
            if lst[i] < 0:                    # Check if negative
                return lst[i]                 # Return the first negative
        i += 1

    # If no negative found
    return "No negatives"

# Task 2
# Invoke the function "find_first_negative" using the following scenario:
# - [3, 5, -1, 7, -2, 8]
# - [2, 10, 7, 0]

print(find_first_negative([3, 5, -1, 7, -2, 8]))  # Expected: -1
print(find_first_negative([2, 10, 7, 0]))         # Expected: "No negatives"
