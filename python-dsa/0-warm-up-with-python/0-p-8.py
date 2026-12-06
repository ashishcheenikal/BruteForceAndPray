def count_digits(n: int) -> int:
    if n == 0:
        return 1
    if n < 0:
        n = n * -1
    count = 0

    while n > 0:
        n = n // 10
        count += 1
    return count


result = count_digits(-1234)
print(result)
