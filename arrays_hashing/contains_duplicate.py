def contains_duplicate(nums):
    seen = { }
    for i in range(len(nums)):
        if nums[i] in seen:
            return True
        else:
            seen[nums[i]] = i
    return False

print(contains_duplicate([1,2,3,1]))
print(contains_duplicate([1,2,3,4]))
print(contains_duplicate([]))

def contains_duplicate_loop(nums):
     seen = set()
     for n in nums:
         if n in seen:
             return True
         else:
             seen.add(n)
     return False

print(contains_duplicate_loop([1,2,3,1]))

def contains_duplicate_onelinear(nums):
    return len(set(nums)) != len(nums)

print(contains_duplicate_onelinear([1,2,3,1]))