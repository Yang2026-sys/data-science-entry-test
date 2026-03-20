def check_divisibility(num, divisor):
    """
    Task 1
    - Check if num is divisible by divisor.
    - Both must be numeric.
    - Return True if divisible, False otherwise.
    """
    # Check if both inputs are numeric
    if not (isinstance(num, (int, float)) and isinstance(divisor, (int, float))):
        return -1

    # Avoid division by zero
    if divisor == 0:
        return False

    return num % divisor == 0


# Task 2: Test cases
print(check_divisibility(10, 2))
print(check_divisibility(7, 3))