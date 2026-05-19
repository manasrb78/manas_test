"""
Factorial Calculator
This module provides functions to calculate the factorial of an integer.
"""


def factorial_iterative(n):
    """
    Calculate factorial using iterative approach.
    
    Args:
        n (int): A non-negative integer
        
    Returns:
        int: The factorial of n
        
    Raises:
        ValueError: If n is negative
        
    Examples:
        >>> factorial_iterative(5)
        120
        >>> factorial_iterative(0)
        1
    """
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers")
    if n == 0 or n == 1:
        return 1
    
    result = 1
    for i in range(2, n + 1):
        result *= i
    return result


def factorial_recursive(n):
    """
    Calculate factorial using recursive approach.
    
    Args:
        n (int): A non-negative integer
        
    Returns:
        int: The factorial of n
        
    Raises:
        ValueError: If n is negative
        
    Examples:
        >>> factorial_recursive(5)
        120
        >>> factorial_recursive(0)
        1
    """
    if n < 0:
        raise ValueError("Factorial is not defined for negative numbers")
    if n == 0 or n == 1:
        return 1
    
    return n * factorial_recursive(n - 1)


def factorial(n):
    """
    Calculate factorial using iterative approach (default method).
    This is the recommended method as it's more efficient.
    
    Args:
        n (int): A non-negative integer
        
    Returns:
        int: The factorial of n
        
    Raises:
        ValueError: If n is negative
        
    Examples:
        >>> factorial(5)
        120
        >>> factorial(0)
        1
    """
    return factorial_iterative(n)


if __name__ == "__main__":
    # Test cases
    test_cases = [0, 1, 5, 10, 15]
    
    print("Factorial Calculator - Test Results\n")
    print("-" * 40)
    
    for num in test_cases:
        result = factorial(num)
        print(f"{num}! = {result}")
    
    print("-" * 40)
    print("\nTesting error handling:")
    try:
        factorial(-5)
    except ValueError as e:
        print(f"Error: {e}")
