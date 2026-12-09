def reverse_list(nums: list[int]) -> list[int]:
    left = 0
    right = len(nums) - 1
    while left < right:
        nums[left], nums[right] = nums[right], nums[left]
        left += 1
        right -= 1

    return nums


print(reverse_list([1, 2, 3, 4, 5, 6, 7, 8, 9]))

# Complexity: \(O(n)\) time and \(O(1)\) auxiliary space. More precisely, there are about \(n/2\) swaps, which is still \(O(n)\).
