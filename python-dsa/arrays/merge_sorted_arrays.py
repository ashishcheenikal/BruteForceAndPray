def merge_sorted_arrays(nums1: list[int], nums2: list[int]) -> list[int]:
    merged_array = []
    p1 = p2 = 0

    while p1 < len(nums1) and p2 < len(nums2):
        if nums1[p1] <= nums2[p2]:
            merged_array.append(nums1[p1])
            p1 += 1
        else:
            merged_array.append(nums2[p2])
            p2 += 1

    while p1 < len(nums1):
        merged_array.append(nums1[p1])
        p1 += 1

    while p2 < len(nums2):
        merged_array.append(nums2[p2])
        p2 += 1

    return merged_array


nums1 = [1, 3, 5]
nums2 = [2, 4, 6]
merged_array = merge_sorted_arrays(nums1, nums2)
print(merged_array)
