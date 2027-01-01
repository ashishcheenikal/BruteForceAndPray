def top_k_frequent(nums: list[int], k: int) -> list[int]:
    frequency = {}
    result = []

    for num in nums:
        frequency[num] = frequency.get(num, 0) + 1

    for key, value in sorted(frequency.items(), key=lambda x: x[1], reverse=True):
        if k == 0:
            break
        result.append(key)
        k -= 1

    return result


nums = [4, 4, 4, 6, 6, 7, 7, 7, 7, 8]
k = 2
print(top_k_frequent(nums, k))
