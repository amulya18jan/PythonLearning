#A. Adding elements

numbers = [10,43,3,21,25,10,11,10]
print(numbers)
numbers.append(6)
print(numbers)
numbers.insert(0,1)
print(numbers)
numbers.extend((26,27))
print(numbers)

#B. Removing elements

numbers.remove(6)
print(numbers)
numbers.pop(3)
print(numbers)
# numbers.clear()
# print(numbers)

# C. Searching and counting

print(numbers.index(1))
print(numbers.count(10))
