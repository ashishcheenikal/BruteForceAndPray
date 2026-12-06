def print_floyds_triangle(n: int) -> None:
    k = 1
    for i in range(n):
        for j in range(i + 1):
            print(k, end=" ")
            k += 1
        print()


print_floyds_triangle(5)
