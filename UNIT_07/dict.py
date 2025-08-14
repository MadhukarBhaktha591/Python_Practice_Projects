#Dictionaries

band = {
    "vocals" : "Plant",
    "guitar" : "Page"
}

band2 = dict(vocals="Plant", guitar="Page")

print(band)
print(band2)

print(type(band))
print(len(band))

#Access items

print(band["vocals"])
print(band.get("guitar"))

#list all keys
print(band.keys())

#list all values
print(band.values())

#list of key values paris as tuples
print(band.items())

# verify a key exists
print("guitar" in band)
print("calbo" in band)

#change values 
band["vocals"] = "Coverdale"
print(band)

band.update({"bass": "JPJ"})
print(band)

#removing items
print(band.pop("vocals")) # only return value by pop
print(band) #it is removed by pop

band["drums"] = "Bonham"
print(band)

print(band.popitem()) #...removes last key value pair as a tuple
print(band)

#delete 
print("some stuffs")
band["drums"] = "Bonham"
print(band)

del band["guitar"]
print(band)


band2.clear()
print(band2)

del band2 #............# del removes the object
# print(band2)

#copy dictionaries
## NOT THE WAY

# band2 = band # create a reference...NOT TO COPY DICTIONARIES
# print("Bad copy!!")
# #both above refere to the same thing

# band2["drums"] = 'Dave'
# print(band)

band2 = band.copy()  ## PERFECT COPY
band2["drums"] = 'Dave'
print("GOOD COPY !!")
print(band)
print(band2)

# OR USE the dict() constructor function

band3 = dict(band)
print("Good copy")
print(band3)

#Nested dictionaries

member1 = {
    "name": "Plant",
    "instrument": "vocals"
}

member2 = {
    "name": "Page",
    "instrument": "guitar"
}

band = {
    "member1" : member1,
    "member2" : member2
}

print(band)
print(band["member1"]["name"])

#SETS

nums = {1,2,3,4}

nums2 = set((1, 2, 3, 4))
print(nums)
print(nums2)
print(type(nums))
print(len(nums))
print(type(nums2))
print(len(nums2))

#NO DUPLICATES ALLOWED IN SET

nums = {3,2,2,1,"A","a"}
print(nums)
print(len(nums))

#True is a dupe of 1, False is a dupe of zero
nums = {1, True , 2, False, 3, 4, 0}
print(nums)

#check if valus si in a set
print(2 in nums)
#NO INDEXES in set

#add a new ele ement go set
nums.add(8)
print(nums)

# add elements from one set to another 
morenums = {5,6,7}
nums.update(morenums)
print(nums)

# merge 2 sets to create a new set
one = {1, 2, 3}
two = {4, 5, 6}

mynewset = one.union(two)
print(mynewset)

# Keep only the duplicates
one = {1, 2, 3}
two = {2, 3, 5}

one.intersection_update(two)
print(one)
print(two)

# Keep everything except the duplicates
one = {1, 2, 3}
two = {2, 3, 5}

one.symmetric_difference_update(two)
print(one)