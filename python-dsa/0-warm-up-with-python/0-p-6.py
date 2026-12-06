def print_pyramid(n: int) -> None:
    for i in range(n):
        for j in range(2 * n):
            if j < n - i - 1:
                print(" ", end="")
            else:
                print(2 * i + 1, end="")
        print()


print_pyramid(5)