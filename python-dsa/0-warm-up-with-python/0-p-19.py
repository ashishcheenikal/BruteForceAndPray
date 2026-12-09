def linear_search(nums: list[int], target: int) -> int | None:
    for i in range(len(nums)):
        if nums[i] == target:
            return i
    return -1


print(linear_search([4, 2, 7, 1, 9], 7))
print(linear_search([10, 20, 30], 10))
print(linear_search([10, 20, 30], 99))
print(linear_search([5, 3, 5, 8], 5))
print(linear_search([], 5))

# Worst-case time	\(O(n)\)
# Auxiliary space	\(O(1)\)