# Problem: Group Anagrams (LeetCode 49), Medium
# Pattern: hash map, grouping by a canonical key
#
# Idea (one or two sentences, no code):
#   Anagrams share the same sorted letters. 
#   Use the sorted word as a dictionary key and a list of words as the value.
#   sorted(word) gives a list, and list cannot be a key(unhashable).
#   Join it into a string: "".join(sorted(word))
#
# Steps:
#   1. seen = {} maps the sorted-letters key to a list of words.
#   2. for each word, join sorted word as key 
#   3. if key not in seen, make empty list,then append the word; return list(seen.values())
#
# Time:  O(n k log k)  - sorting one word costs k log k, and you do it for n words.
# Space: O(n k)  - the map stores all n words, each up to k letters long.
#
# Edge cases tested: [""],["a"],["abc","xyz"] a single word, and words with no anagram partner.
# Mistakes: 1. i reused the counter-dictionary pattern from Valid Anagram, which compares two words but can't group many.
#           2. Tried a list as a dictionary key, which raised TypeError: unhashable type: 'list'. Fix: "".join(sorted(word)).
#           3. Named the parameter str, which shadows Python's built-in str. i renamed it with words.
# Brute Force: for each word, scan every other word and check whether the two are anagrams, by comparing sorted letters. 
#              Mark the words already used so they're not grouped twice. 
#              Time is about O(n² · k log k), because every pair is compared and each comparison sorts. 
#              The hash-map version is better because the sorted word acts as a label, so each word is sorted once and placed directly into its group.
# Redo: 25 Dec: solve from a blank file under 15 minutes, with no notes.

def group_anagrams(words):
    seen = { }
    for s in words:
        key = "".join(sorted(s))
        if key not in seen:
            seen[key] = []
        seen[key].append(s)
    return list(seen.values())

print(group_anagrams(["eat","tea","tan","ate","nat","bat"]))

