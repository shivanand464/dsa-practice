# print(sorted("eat"))
# print(sorted("tea"))
# print(sorted("ate"))

# print("".join(sorted("eat")))

# d = { }
# d[("a","e","t")] = 1
# print(d)

def group_anagrams(words):
    seen = { }
    for s in words:
        key = "".join(sorted(s))
        if key not in seen:
            seen[key] = []
        seen[key].append(s)
    return list(seen.values())

print(group_anagrams(["eat","tea","tan","ate","nat","bat"]))

# Problem: Two Sum (LeetCode 1), Easy
# Pattern: hash map
#
# Idea (one or two sentences, no code):
#   For each number, check whether the number I need (target - x)
#   was already seen. If yes, return both indexes.
#
# Steps:
#   1. seen = {} maps number -> index
#   2. for each number, compute partner = target - number
#   3. if partner is in seen, return [seen[partner], i]; else store number
#
# Time:  O(n)  - one pass, each dictionary lookup is O(1) on average
# Space: O(n)  - seen can hold up to n numbers
#
# Edge cases tested: [3, 3] with 6, an answer at the end of the list
# Mistakes I made: checked nums[i] in seen instead of partner in seen
# Brute force: two nested loops, O(n^2) time, O(1) space
# Redo: <date>