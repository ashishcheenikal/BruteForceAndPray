def two_sum(nums: list[int], target: int) -> list[int]:
    nums_to_index = {}
    for index, num in enumerate(nums):
        balance = target - num
        if balance in nums_to_index:
            return [nums_to_index[balance], index]
        nums_to_index[num] = index


nums = [2, 7, 11, 15]
target = 9
print(two_sum(nums, target))
