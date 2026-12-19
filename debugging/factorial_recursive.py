#!/usr/bin/python3
import sys


def factorial(n):
    """
    Calculate the factorial of a number using recursion.

    Description:
        Returns n! (n factorial), the product of all positive integers
        less than or equal to n. The recursion stops at 0, where 0! is 1.

    Parameters:
        n (int): A non-negative integer whose factorial is computed.

    Returns:
        int: The factorial of n.
    """
    if n == 0:
        return 1
    else:
        return n * factorial(n-1)


f = factorial(int(sys.argv[1]))
print(f)
