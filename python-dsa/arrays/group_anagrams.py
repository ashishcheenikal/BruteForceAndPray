from collections import Counter


def group_anagrams(strs: list[str]) -> list[list[str]]:
    anagrams_groups = {}

    for value in strs:
        key = frozenset(Counter(value).items())
        anagrams_groups.setdefault(key, []).append(value)

    return list(anagrams_groups.values())


strs = ["listen", "silent", "enlist", "inlets"]
print(group_anagrams(strs))
strs = ["cat", "dog", "sun"]
print(group_anagrams(strs))
strs = ["ab", "ba", "abc", "cab", "bca", "xyz"]
print(group_anagrams(strs))
strs = ["aab", "aba", "baa", "abb", "bab", "bba"]
print(group_anagrams(strs))
strs = [""]
print(group_anagrams(strs))
strs = []
print(group_anagrams(strs))
