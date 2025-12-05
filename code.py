lit = []
ifContinue = 'yes'
while ifContinue == 'yes':
  lit.append(int(input("What number do you want to add to your list?: ")))
  ifContinue = input("Do you want to add anymore numbers to the list?(yes/no): ")
targetValueIs = int(input("What is the target value?(integer): "))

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

print(twoSum(lit, targetValueIs))
                
