def print_triangle(n: int) -> None:
    for i in range(n):
        for j in range(i):
            print("*", end=" ")
        print()


print_triangle(5)
