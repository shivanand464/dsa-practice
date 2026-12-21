def is_anagram(s,t):
    count_s = { }
    count_t = { }
    if len(s) != len(t):
        return False
    for cs in s:
        if cs in count_s:
            count_s[cs] += 1
        else:
            count_s[cs] = 1
    for ct in t:
        if ct in count_t:
            count_t[ct] += 1
        else:
            count_t[ct] = 1
    return count_s == count_t

print(is_anagram("anagram", "nagaram"))   # expect True
print(is_anagram("rat", "car"))           # expect False