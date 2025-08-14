users = ['Madhu', 'Shrajan', 'Adithi']

data = ['Madhu', 42, True]

emptylist = []

print("Madhu" in emptylist)

print(users[0])
print(users[-2])

print(users.index('Adithi'))

print(users[0:2])
print(users[1:])
print(users[-3:-1])

print(len(data))

users.append('Pratiksha')
print(users)

users += ['Thejas']
print(users)

users.extend(['Bharat', 'Ankit'])
print(users)

# users.extend(data)
# print(users)

users.insert(0, 'Vansh')
print(users)

users[2:2] = ['Eddie', 'Alex']
print(users)

users[1:3] = ['Navya', 'Apeksha']
print(users)

users.remove('Vansh')
print(users)

print(users.pop())
print(users)

del users[0]
print(users)

# del data #entirely deleted
# print(data)

data.clear()
print(data)

users[1:2] = ['dave']  # dave came last after sorting
users.sort() #lower comes after caps...
print(users)

users.sort(key=str.lower)
print(users)

nums = [4,42,78,1,5]
nums.reverse()
print(nums)

# nums.sort()
# print(nums)
# nums.sort(reverse=True)
# print(nums)

print(sorted(nums, reverse=True))
print(nums)

numscopy = nums.copy()
mynums = list(nums)
mycopy = nums[:]

print(nums == numscopy )
print(nums == mynums )
print(nums == mycopy)

numscopy.pop()
print(nums)
print(nums == numscopy )

mynums.pop()
print(nums)
print(nums == mynums )

mycopy.pop()
print(nums)
print(nums == mycopy)

print(type(nums))

mylist = list([1, "Neil", True])
print(mylist)

mytuple = tuple(('Dave',43,True))
print(mytuple)


anothertuple = (1, 4, 2,8,2,2) # packing the tuple
print(type(mytuple))
print(type(anothertuple))


newlist = list(mytuple)
print(newlist)
newlist.append('Neil')
newtuple = tuple(newlist)
print(newtuple)

#unpacking a tuple
(one, *two, hey) = anothertuple 
print(one)
print(two)
print(hey)

print(anothertuple.count(2))
