def contains_duplicate(nums: list[int]) -> bool:
    duplicate = {}

    for num in nums:
        if num in duplicate:
            return True
        else:
            duplicate[num] = duplicate.get(num, 0) + 1
    return False


def contains_duplicate_1(nums: list[int]) -> bool:
    seen = set()

    for num in nums:
        if num in seen:
            return True
        seen.add(num)

    return False


def contains_duplicate_2(nums: list[int]) -> bool:
    return len(nums) != len(set(nums))


nums = [1, 1, 1, 3, 3, 4, 3, 2, 4, 2]
print(contains_duplicate(nums))
print(contains_duplicate_1(nums))
print(contains_duplicate_2(nums))


# Complexity comparison
# Approach	Time	Extra space
# Your dictionary	\(O(n)\) average	\(O(n)\)
# seen set	\(O(n)\) average	\(O(n)\)
# len(nums) != len(set(nums))	\(O(n)\) average	\(O(n)\)
# All three are efficient. The set-based loop is a great balance of clarity and performance.
