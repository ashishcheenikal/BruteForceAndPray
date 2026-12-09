def find_second_largest(nums: list[int]) -> int | None:

    # if len(nums) <= 1:
    #     raise IndexError("ONLY ONE ELEMENT OR EMPTY LIST")

    largest: int | None = None
    second_largest: int | None = None

    for num in nums:
        if largest is None or num > largest:
            second_largest = largest
            largest = num

        elif num < largest and (second_largest is None or num > second_largest):
            second_largest = num

    return second_largest


print(find_second_largest([12, 2, 3, 4, 5, 6, 7]))
print(find_second_largest([-5, -2, -10]))
print(find_second_largest([7]))
print(find_second_largest([4, 4, 4, 3]))
print(find_second_largest([4, 4, 4, 4]))

# Complexity
# - Time: \(O(n)\) — you traverse the list once.
# - Auxiliary space: \(O(1)\) — you only store a running maximum.
