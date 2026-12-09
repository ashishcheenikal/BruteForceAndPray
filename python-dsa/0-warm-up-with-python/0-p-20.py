def count_frequency(nums: list[int]) -> dict[int, int]:
    frequency = {}
    for num in nums:
        if num in frequency:
            frequency[num] += 1
        else:
            frequency[num] = 1

    return frequency


print(count_frequency([1, 2, 2, 3, 1, 1]))
print(count_frequency([5, 5, 5, 5]))
print(count_frequency([1, 2, 3, 4]))
print(count_frequency([]))

# Complexity analysis
# Metric	Complexity
# Time	\(O(n)\) average
# Auxiliary space	\(O(k)\)

# Here, n is the number of elements and k is the number of distinct elements.

# Dictionary lookups and updates take \(O(1)\) average time.
