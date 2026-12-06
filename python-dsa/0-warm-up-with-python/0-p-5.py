def print_right_triangle(n: int) -> None:
    for i in range(n):
        for j in range(n):
            if j < n - i - 1:
                print(" ",end="")
            else:
                print("*", end="")
        print()


print_right_triangle(5)
