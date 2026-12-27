# def remove_duplicates(nums: list[int]) -> int:

#     if not nums:
#         return 0

#     slow = 0
#     fast = 0
#     for num in nums:
#         if nums[slow] == nums[fast] or nums[slow] > nums[fast]:
#             fast += 1
#         else:
#             slow += 1
#             nums[slow], nums[fast] = nums[fast], nums[slow]
#             fast += 1
#             print(nums)

#     return slow + 1


# # nums = [0, 0, 1, 1, 1, 2, 2, 3, 3, 4]
# nums = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
# # nums = [1, 1, 2]
# print(remove_duplicates(nums))


def remove_duplicates(nums: list[int]) -> int:
    if not nums:
        return 0

    slow = 0

    for fast in range(1, len(nums)):
        if nums[fast] != nums[slow]:
            slow += 1
            nums[slow] = nums[fast]

    return slow + 1


# nums = [0, 0, 1, 1, 1, 2, 2, 3, 3, 4]
nums = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
# nums = [1, 1, 2]
print(remove_duplicates(nums))
