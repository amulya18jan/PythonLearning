#A. Adding elements

numbers = [10,43,3,21,25,11]
print(numbers)
numbers.append(6)
print(numbers)
numbers.insert(0,1)
print(numbers)
numbers.extend((26,27))
print(numbers)
print(numbers[::-1])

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

# D. Sorting and reversing
numbers.sort()
print(numbers)

numbers.reverse()

print(numbers)

#E. Copying a list
new_numbers = numbers.copy()
print(new_numbers)
enumerate(new_numbers)
print(new_numbers)

