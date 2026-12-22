def two_sum(nums,target):
    seen = { }
    for i in range(len(nums)):
        partner = target - nums[i]
        if partner in seen:
            return [seen[partner],i]
        else:
            seen[nums[i]] = i

print(two_sum([2,7,11,15], 9))   # expect [0, 1]
print(two_sum([3,3], 6))         # expect [0, 1]
print(two_sum([3,2,4], 6))       # expect [1, 2]