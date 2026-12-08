# Remember the relationship:
# \[
# LCM(a,b)=\frac{|a\times b|}{GCD(a,b)}
# \]


def find_gcd(n: int, m: int) -> int:
    n = abs(n)
    m = abs(m)

    while m != 0:
        # swapping 
        # temp = n 
        # n = m
        # m = temp % m
        # multiple assignment (tuple unpacking).
        n, m = m, n % m

    return n

def find_lcm(n: int, m: int) -> int:
    if n == 0 or m == 0:
        return 0

    gcd_value = find_gcd(n, m)

    return abs((n // gcd_value) * m)

print(find_lcm(12, 18))

# Complexity: \(O(\log(\min(|n|,|m|)))\) time for nonzero inputs, and \(O(1)\) auxiliary space.




"""
===========================================================
                 GCD / HCF AND LCM
===========================================================

1. DEFINITIONS
--------------

GCD (Greatest Common Divisor) = HCF (Highest Common Factor).

GCD/HCF:
    The largest positive integer that divides BOTH numbers
    exactly, without leaving a remainder.

    Mental model: Find the BIGGEST equal piece that fits
    into both numbers.

LCM (Least Common Multiple):
    The smallest positive integer that is divisible by
    BOTH numbers.

    Mental model: Find the SMALLEST point where multiples
    of both numbers meet.

FACTORS vs MULTIPLES:
    Factors  -> Numbers that divide a given number exactly.
    Multiples -> Results obtained by multiplying a number
                 by 1, 2, 3, 4, ...

EXAMPLE: 12 and 18

    Factors of 12:   1, 2, 3, 4, 6, 12
    Factors of 18:   1, 2, 3, 6, 9, 18

    Common factors:  1, 2, 3, 6
    GCD/HCF:         6

    Multiples of 12: 12, 24, 36, 48, 60, ...
    Multiples of 18: 18, 36, 54, 72, ...

    First common positive multiple: 36
    LCM: 36


2. WHEN TO USE GCD vs LCM (INTERVIEW CLUES)
--------------------------------------------

USE GCD / HCF when the problem asks for:
    - Largest equal-sized pieces with no leftovers.
    - Maximum number of identical groups.
    - Greatest number that divides multiple numbers.
    - Simplifying fractions.
    - Finding the largest common unit or size.

    Think: What is the BIGGEST value that divides all
    the given numbers exactly?

USE LCM when the problem asks for:
    - Smallest number divisible by multiple numbers.
    - When repeating events/cycles happen together again.
    - Synchronizing recurring schedules or intervals.
    - Finding a common denominator for fractions.
    - Finding the smallest common repeating interval.

    Think: What is the SMALLEST positive value that is
    divisible by all the given numbers?

MEMORY TRICK:
    GCD = Greatest Divisor  -> Think BIGGEST piece.
    LCM = Least Multiple    -> Think SMALLEST meeting point.

    GCD divides DOWN.
    LCM counts UP.


3. GCD — BRUTE FORCE APPROACH
-----------------------------

    Start with min(a, b), because a common divisor cannot
    be larger than the smaller number.

    Check candidates from largest to smallest.
    The first number that divides both exactly is the GCD.

    Time Complexity: O(min(a, b))
    Space Complexity: O(1)

    This is easy to understand but inefficient for large
    numbers.


4. GCD — OPTIMIZED EUCLIDEAN ALGORITHM
--------------------------------------

MATHEMATICAL PROPERTY:

    gcd(a, b) = gcd(b, a % b)

    Why does it work?

    When a is divided by b:

        a = quotient * b + remainder

    Any common divisor of a and b must also divide their
    remainder. Therefore, replacing (a, b) with
    (b, a % b) does not change their GCD.

    Repeat until the remainder becomes zero.

ALGORITHM:
    1. Replace a with b.
    2. Replace b with a % b (using the OLD values).
    3. Repeat while b != 0.
    4. When b becomes zero, a contains the GCD.

    Example: GCD(48, 18)

        (48, 18) -> remainder = 12
        (18, 12) -> remainder = 6
        (12, 6)  -> remainder = 0

        GCD = 6

PYTHON MULTIPLE ASSIGNMENT:

    a, b = b, a % b

    Python evaluates both right-hand-side expressions
    using the old values before assigning the new values.
    No temporary variable is required.

    Time Complexity: O(log(min(a, b))) for positive inputs.
    Space Complexity: O(1) (iterative implementation).


5. GCD — EDGE CASES
-------------------

    gcd(12, 18)   = 6
    gcd(18, 12)   = 6   # Order does not matter.

    gcd(12, 12)   = 12  # GCD of identical numbers is itself.

    gcd(0, 12)    = 12
    gcd(12, 0)    = 12  # GCD(0, n) = |n|

    gcd(0, 0)     = 0   # Programming convention.
                              Mathematically, GCD(0, 0)
                              is undefined.

    gcd(-12, 18)  = 6
    gcd(-12, -18) = 6

WHY USE abs()?
    GCD is conventionally non-negative. Divisibility is
    unaffected by the signs of the input numbers.

    Normalize both inputs using abs() before applying
    Euclid's algorithm.


6. LCM — OPTIMIZED APPROACH
---------------------------

MATHEMATICAL FORMULA:

    LCM(a, b) = |a * b| / GCD(a, b)

    Since GCD is already calculated efficiently using
    Euclid's algorithm, LCM can also be calculated efficiently.

WHY DIVIDE BEFORE MULTIPLYING?

    Prefer:

        (a // gcd_value) * b

    Instead of:

        (a * b) // gcd_value

    Both are mathematically equivalent for non-zero inputs.

    Dividing first reduces the intermediate multiplication
    result. This is especially useful in C++ and Java,
    where fixed-width integer types can overflow.

    Python integers support arbitrary precision, but
    dividing first is still a good general coding habit.

LCM EDGE CASES:

    lcm(12, 18)    = 36
    lcm(4, 6)      = 12
    lcm(7, 13)     = 91
    lcm(12, 12)    = 12

    lcm(0, 5)      = 0
    lcm(5, 0)      = 0
    lcm(0, 0)      = 0  # Programming convention.

    lcm(-12, 18)   = 36
    lcm(-12, -18)  = 36

IMPORTANT:
    Always check whether either input is zero BEFORE
    applying the LCM formula.

    Our GCD implementation returns 0 for gcd(0, 0).
    Dividing by that GCD would cause ZeroDivisionError.

    Conventionally, LCM is defined as non-negative,
    with LCM(0, n) = 0, including LCM(0, 0) = 0.


7. IMPORTANT RELATIONSHIP BETWEEN GCD AND LCM
----------------------------------------------

    GCD(a, b) * LCM(a, b) = |a * b|

    Example:

        GCD(12, 18) = 6
        LCM(12, 18) = 36

        6 * 36 = 12 * 18
        216 = 216

    This identity is useful for manually verifying results.

    Note: The identity holds for all integer inputs when
    using the non-negative LCM convention.


8. COMPLEXITY SUMMARY
---------------------

    GCD - Brute Force:
        Time:  O(min(a, b))
        Space: O(1)

    GCD - Euclidean Algorithm:
        Time:  O(log(min(a, b))) for positive inputs.
        Space: O(1)

    LCM - Using Euclidean GCD:
        Time:  O(log(min(a, b))) for nonzero inputs.
        Space: O(1)


9. INTERVIEW PROBLEM-SOLVING CHECKLIST
--------------------------------------

    Before coding, ask:

    1. Is the problem asking for the biggest common divisor?
       -> GCD / HCF

    2. Is it asking for the smallest common multiple?
       -> LCM

    3. Are the numbers large?
       -> Prefer Euclidean algorithm for GCD.

    4. Does LCM need to be calculated?
       -> Reuse GCD and apply the LCM formula.

    5. Are zero and negative inputs possible?
       -> Handle edge cases explicitly.

    6. Is integer overflow possible in the language?
       -> Divide before multiplying when calculating LCM.


===========================================================
KEY TAKEAWAY:

GCD = Biggest number that divides both.
LCM = Smallest positive number divisible by both.

Euclidean algorithm:
    Keep replacing (a, b) with (b, a % b)
    until b == 0. The remaining a is the GCD.
===========================================================
"""
