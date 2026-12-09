def find_maximum(nums: list[int]) -> int:
    max_value = float("-inf")

    for num in nums:
        # if num > max_value:
        #     max_value = num
        max_value = max(max_value, num)

    return max_value


print(find_maximum([12, 2, 3, 4, 5, 6, 7]))  # 12
print(find_maximum([-5, -2, -10]))  # -2
print(find_maximum([7]))  # 7

# Complexity
# - Time: \(O(n)\) — you traverse the list once.
# - Auxiliary space: \(O(1)\) — you only store a running maximum.
