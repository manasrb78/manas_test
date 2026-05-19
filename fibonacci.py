"""
Fibonacci Series Calculator
This module provides functions to calculate Fibonacci numbers and generate Fibonacci series.
"""


def fibonacci_iterative(n):
    """
    Calculate the nth Fibonacci number using iterative approach.
    Most efficient method with O(n) time complexity and O(1) space complexity.
    
    Args:
        n (int): The position in the Fibonacci series (0-indexed)
        
    Returns:
        int: The nth Fibonacci number
        
    Raises:
        ValueError: If n is negative
        
    Examples:
        >>> fibonacci_iterative(0)
        0
        >>> fibonacci_iterative(6)
        8
        >>> fibonacci_iterative(10)
        55
    """
    if n < 0:
        raise ValueError("Position must be non-negative")
    if n == 0:
        return 0
    if n == 1:
        return 1
    
    a, b = 0, 1
    for _ in range(2, n + 1):
        a, b = b, a + b
    return b


def fibonacci_recursive(n):
    """
    Calculate the nth Fibonacci number using recursive approach.
    Elegant but slower with O(2^n) time complexity. Not recommended for large n.
    
    Args:
        n (int): The position in the Fibonacci series (0-indexed)
        
    Returns:
        int: The nth Fibonacci number
        
    Raises:
        ValueError: If n is negative
        
    Examples:
        >>> fibonacci_recursive(0)
        0
        >>> fibonacci_recursive(6)
        8
        >>> fibonacci_recursive(10)
        55
    """
    if n < 0:
        raise ValueError("Position must be non-negative")
    if n == 0:
        return 0
    if n == 1:
        return 1
    
    return fibonacci_recursive(n - 1) + fibonacci_recursive(n - 2)


def fibonacci_dp(n):
    """
    Calculate the nth Fibonacci number using dynamic programming.
    Fast with O(n) time complexity but uses O(n) space.
    
    Args:
        n (int): The position in the Fibonacci series (0-indexed)
        
    Returns:
        int: The nth Fibonacci number
        
    Raises:
        ValueError: If n is negative
        
    Examples:
        >>> fibonacci_dp(0)
        0
        >>> fibonacci_dp(6)
        8
        >>> fibonacci_dp(10)
        55
    """
    if n < 0:
        raise ValueError("Position must be non-negative")
    if n == 0:
        return 0
    if n == 1:
        return 1
    
    dp = [0] * (n + 1)
    dp[1] = 1
    for i in range(2, n + 1):
        dp[i] = dp[i - 1] + dp[i - 2]
    return dp[n]


def fibonacci_series(count):
    """
    Generate the first n Fibonacci numbers.
    
    Args:
        count (int): Number of Fibonacci numbers to generate
        
    Returns:
        list: List containing the first 'count' Fibonacci numbers
        
    Raises:
        ValueError: If count is negative
        
    Examples:
        >>> fibonacci_series(5)
        [0, 1, 1, 2, 3]
        >>> fibonacci_series(10)
        [0, 1, 1, 2, 3, 5, 8, 13, 21, 34]
    """
    if count < 0:
        raise ValueError("Count must be non-negative")
    if count == 0:
        return []
    
    series = []
    a, b = 0, 1
    for _ in range(count):
        series.append(a)
        a, b = b, a + b
    return series


def fibonacci(n):
    """
    Calculate the nth Fibonacci number using iterative approach (default method).
    This is the recommended method as it's efficient and clean.
    
    Args:
        n (int): The position in the Fibonacci series (0-indexed)
        
    Returns:
        int: The nth Fibonacci number
        
    Raises:
        ValueError: If n is negative
        
    Examples:
        >>> fibonacci(0)
        0
        >>> fibonacci(6)
        8
        >>> fibonacci(10)
        55
    """
    return fibonacci_iterative(n)


if __name__ == "__main__":
    # Test cases
    print("Fibonacci Series Calculator - Test Results\n")
    print("-" * 50)
    print("Individual Fibonacci Numbers:")
    print("-" * 50)
    
    test_positions = [0, 1, 5, 10, 15, 20]
    for pos in test_positions:
        result = fibonacci(pos)
        print(f"F({pos:2d}) = {result}")
    
    print("\n" + "-" * 50)
    print("Fibonacci Series (first 15 numbers):")
    print("-" * 50)
    series = fibonacci_series(15)
    print(series)
    
    print("\n" + "-" * 50)
    print("Performance Comparison (n=10):")
    print("-" * 50)
    n = 10
    print(f"Iterative:   F({n}) = {fibonacci_iterative(n)}")
    print(f"DP Method:   F({n}) = {fibonacci_dp(n)}")
    print(f"Recursive:   F({n}) = {fibonacci_recursive(n)}")
    
    print("\n" + "-" * 50)
    print("Error Handling Test:")
    print("-" * 50)
    try:
        fibonacci(-5)
    except ValueError as e:
        print(f"Error caught: {e}")
