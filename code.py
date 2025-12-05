def twoSum(nums, target):
    index1 = 0
    index2 = 0
    for value in nums:
        index2 = 0
        for number in nums:
            if value + number == target:
                return index1, index2
            index2 += 1
        index1 += 1

lit = [20, 8, 57, 8, 93, 7, 4, 9, 57, 284, 893, 86, 72, 64, 1, 78, 92, 48]

print(twoSum(lit, 10))
                
