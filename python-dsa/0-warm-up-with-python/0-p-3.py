def print_number_triangle(n: int) -> None:
    for i in range(n):
        for j in range(i+1):
            print(j+1, end=" ")
        print()

print_number_triangle(5)
