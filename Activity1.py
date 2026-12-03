my_dict = {"name" : "Madhav", "age" : 12, "Grade" :7, "city" : "Trivandrum"}
print(my_dict)
#To get the value from a dictionary instead of using the index number we can use square brakets to get the vaalue or use the .get method. In both the ways we can get the result.
print(my_dict["name"])
print(my_dict.get("city"))

my_dict["name"] = "Madhav Vinoj Nair" #We are updating the value.
my_dict["school"] = "Sarvodaya Vidyalaya ICSE" #We are adding a value to the dictionary.
print(my_dict)

my_dict.pop("city") #We are removing a single value from the dictionary using key names.
print(my_dict)
# my_dict.clear() #We are removing all the values from the dictionary.
# print(my_dict)

print(len(my_dict)) #We are getting the length of the dictionary.

for i in my_dict:
    print(my_dict[i]) #We are printing the values of the dictionary using for loop.