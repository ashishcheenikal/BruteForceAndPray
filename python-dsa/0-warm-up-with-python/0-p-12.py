# def find_gcd(n: int, m: int) -> int:
#     candidate = min(n, m)

#     while candidate > 0:
#         if n % candidate == 0 and m % candidate == 0:
#             return candidate
#         candidate -= 1

#     return 0


# print(find_gcd(100, 25))

# Complexity
# - Time: \(O(\min(a,b))\)
# - Auxiliary space: \(O(1)\)

# Optimize using Euclidean algorithm - because if the number is larger, we are checking by decreasing it by 1

# GCD(a,b)=GCD(b,a\bmod b)
# Check the PYNOTE.md for more details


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


print(find_gcd(18,48))
