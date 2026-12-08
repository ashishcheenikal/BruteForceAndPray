def factorial(n: int) -> int:
    if n <= 1:
        return 1
    return n * factorial(n - 1)


print(factorial(0))

# Complexity: \(O(n)\) time and \(O(n)\) auxiliary space due to recursive function calls.