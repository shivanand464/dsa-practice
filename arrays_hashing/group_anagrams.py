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

# Time :O(n.k log k)
# 1. the outer loop runs over the words, not letters, so n iterations.
# 2. inside it, sorted(word) sorts the letters of one word. Sorting k letters costs k log k.
# 3. so the total is n * k log k.

# if words are and k is small(say at most 100), people often say "about O(n)", but in an interview, say O(n . k log k) and explain it like this.LookupError

# A faster variant uses the letter-count trick from Valid Anagram as the key, which makes each word cost O(k) instead of k log k. That's an interview follow-up, and you can try it another day.

# Space: O(n.k)

# You store all n words, and each has up to k letters, so the dictionary holds n × k characters in total (plus the keys, which are about the same size).

# Tracker line to remember

# "Key idea: anagrams share the same sorted letters, so use the sorted word as a dictionary key. A list can't be a key, so join it into a string. Time O(n k log k), space O(n k)."