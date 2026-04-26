file = open('numbers.txt', 'r')
lines = file.readlines()
file.close()

nums = []
for line in lines:
    number = int(line)
    nums.append(number)

total = sum(nums)

i = len(nums)
if i > 0:
    avg = total / i
else:
    avg = 0
    
largest = max(nums)
smallest = min(nums)

print('Sum:', total)    
print('Average:', avg)
print('Count:', i)
print('Largest:', largest)
print('Smallest:', smallest)
