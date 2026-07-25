fruits = ["apple", "banana", "cherry"]

scores = []
scores2 = list()

letters = list("Python")
numbers = list(range(5))
evens = list(range(0, 11, 2))

zeros = [0] * 500


squares = [n**2 for n in range(6)]

print(fruits)
print(letters)
print(numbers)
print(evens)
print(zeros)
print(squares)


letters = ["a", "b", "c", "d", "e"]

print(letters[0])
print(letters[2])
print(letters[-1])
print(letters[-2])

letters[1] = "8"
print(letters)

# print(letters[9])



nums = [10, 20, 30, 40, 50]

print(nums[1:4])
print(nums[:3])
print(nums[2:])
print(nums[:])
print(nums[::2])
print(nums[::-1])
print(nums[-2:])
print(nums[10:99])


nums = [10, 20, 30, 40, 50]
nums[1:3] = [99]
print(nums)

nums[1:2] = [1, 2, 3]
print(nums)

del nums[0:2]
print(nums)
