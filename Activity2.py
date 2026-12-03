friend = {"name": "Parthiv", "age": 12, "Grade": 7, "city": "Trivandrum", "school": "Sarvodaya Vidyalaya ICSE"}
print(friend)
friend["name"] = "Parthiv R Mahesh" #We are updating the value.
friend["hobby"] = "Playing Free Fire" #We are adding a value to the dictionary.
print(friend)

friend.pop("city") #We are removing a single value from the dictionary using key names.
print(friend)

#friend.clear() #We are removing all the values from the dictionary.
#print(friend)

print(len(friend)) #We are getting the length of the dictionary.

for i in friend:
    print(friend[i]) #We are printing the values of the dictionary using for loop.