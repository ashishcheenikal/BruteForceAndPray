def reverse_number(n: int) -> int:
    original_number = n
    if n < 10 and n > -10:
        return n

    new_number = 0
    if n < 0:
        n *= -1

    while n > 0:
        new_number = new_number * 10 + n % 10
        n = n // 10

    if original_number < 0:
        new_number *= -1

    return new_number


print(reverse_number(0))

# Complexity: \(O(d)\) time, where \(d\) is the number of digits, and \(O(1)\) auxiliary space.