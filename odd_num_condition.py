import random

start = 10
end = 99

list1 = random.sample([i for i in range(start, end) if i%2 !=0], 10)
print(list1)