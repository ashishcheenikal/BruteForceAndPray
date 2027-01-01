def is_anagram(s: str, t: str) -> bool:
    if len(s) != len(t):
        return False

    freq_of_s = {}
    freq_of_t = {}

    for char in s:
        freq_of_s[char] = freq_of_s.get(char, 0) + 1

    for char in t:
        freq_of_t[char] = freq_of_t.get(char, 0) + 1

    return freq_of_s == freq_of_t


s = "rat"
t = "car"
# Expected: False
print(is_anagram(s, t))
s = "anagram"
t = "nagaram"
# Expected: True
print(is_anagram(s, t))


# An alternative using modern Python

# from collections import Counter

# def is_anagram(s: str, t: str) -> bool:
#     return Counter(s) == Counter(t)
