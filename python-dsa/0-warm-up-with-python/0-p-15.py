def fibonacci(n: int) -> int:
    if n == 0:
        return 0
    if n == 1:
        return 1

    return fibonacci(n - 1) + fibonacci(n - 2)


print(fibonacci(8))


# \[
# F(n)=F(n-1)+F(n-2)
# \]

# Metric	Recursive solution
# Time	\(O(2^n)\) upper bound
# Auxiliary space	\(O(n)\) recursion stack


def fib_iterative(n):
    if n <= 1:
        return n

    prev2, prev1 = 0, 1  # Represents fib(0) and fib(1)

    for i in range(2, n + 1):
        current = prev1 + prev2
        prev2, prev1 = prev1, current  # Slide the window forward

    return prev1


print(fib_iterative(5))


"""
====================================================================
FIBONACCI SEQUENCE: 3 APPROACHES & COMPLEXITY NOTES
====================================================================
Sequence: 0, 1, 1, 2, 3, 5, 8, 13, 21...
Definition: fib(0) = 0, fib(1) = 1, fib(n) = fib(n-1) + fib(n-2)

SUMMARY COMPARISON:
1. Naive Recursion : Time = O(2^n) | Space = O(n)
2. Memoization     : Time = O(n)   | Space = O(n)
3. Iterative       : Time = O(n)   | Space = O(1)
====================================================================
"""

# ------------------------------------------------------------------
# 1. NAIVE RECURSION (Top-Down)
# ------------------------------------------------------------------
# Notes:
# - Directly translates the mathematical formula into code.
# - Very slow for large n because it recalculates the same overlapping
#   subproblems repeatedly (e.g., fib(5) computes fib(2) 3 times).
#
# Time Complexity : O(2^n) -> Each call branches into 2 recursive calls.
# Space Complexity: O(n)   -> Maximum depth of the recursion call stack.

# def fib_naive(n):
#     if n <= 1:
#         return n
#     return fib_naive(n - 1) + fib_naive(n - 2)


# ------------------------------------------------------------------
# 2. MEMOIZATION (Top-Down Dynamic Programming)
# ------------------------------------------------------------------
# Notes:
# - Caches each computed result in a dictionary (memo) on first run.
# - Subsequent calls for the same n return the stored value in O(1),
#   collapsing the exponential recursion tree into a linear chain.
#
# Time Complexity : O(n) -> Each subproblem from 0 to n is solved once.
# Space Complexity: O(n) -> O(n) for memo dictionary + O(n) call stack.

# def fib_memo(n, memo=None):
#     if memo is None:
#         memo = {}
#     if n in memo:
#         return memo[n]
#     if n <= 1:
#         return n

#     memo[n] = fib_memo(n - 1, memo) + fib_memo(n - 2, memo)
#     return memo[n]


# Built-In Python Shortcut

# In standard Python, you can also add @functools.cache above the naive recursive function to get the exact same behavior automatically:

# from functools import cache

# @cache
# def fib(n):
#     if n <= 1:
#         return n
#     return fib(n - 1) + fib(n - 2)


# ------------------------------------------------------------------
# 3. BOTTOM-UP ITERATIVE (Space-Optimized Dynamic Programming)
# ------------------------------------------------------------------
# Notes:
# - Builds the answer upward from fib(0) and fib(1) using a loop.
# - Eliminates recursion stack overhead and only keeps the last two
#   values in memory rather than storing the full sequence.
#
# Time Complexity : O(n) -> Single loop running from 2 to n.
# Space Complexity: O(1) -> Uses only a fixed number of variables.

# def fib_iterative(n):
#     if n <= 1:
#         return n

#     prev2, prev1 = 0, 1
#     for _ in range(2, n + 1):
#         current = prev1 + prev2
#         prev2, prev1 = prev1, current

#     return prev1


# Quick verification
# if __name__ == "__main__":
#     n = 10
#     print(f"Naive ({n})     :", fib_naive(n))      # Output: 55
#     print(f"Memo ({n})      :", fib_memo(n))       # Output: 55
#     print(f"Iterative ({n}) :", fib_iterative(n))  # Output: 55
