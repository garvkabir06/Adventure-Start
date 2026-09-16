info = {
   "name" : "Garv Kabir",
   "Age" : "20",
   "Skill" : "Programming",
   "Course" : "BCA Plus AIML",
   "Qualification" : "12th passed",
   "Residence" : "Agra",
   "eligible" : True,
}
print(info)

# print(info["Name2"]) this command throw error

# this will throw none if key isn't present
print(info.get("Name2"))

# to show all keys
print(info.keys())

# Second method for keys
info = {"Name" : "Garv", "Age" : 20, "Eligible" : True}
print(info)
for key in info.keys():
   print(info[key])

# for values

info = {"Name" : "Garv", "Age" : 20, "Eligible" : True}
print(info.values())

# using f-string

Info = {"Name" : "Garv", "Age" : 20, "Eligible" : True}
for key in info.keys():
   print(f"The values of the corresponding {key} is : {info[key]}")

# Accessing multiple values

info1 = {
   "name" : "Garv Kabir",
   "Age" : "20",
   "Skill" : "Programming",
   "Course" : "BCA Plus AIML",
   "Qualification" : "12th passed",
   "Residence" : "Agra",
   "eligible" : True,
}
print(info1.values())

#Accessing the keys 

info2 = {
   "name" : "Garv Kabir",
   "Age" : "20",
   "Skill" : "Programming",
   "Course" : "BCA Plus AIML",
   "Qualification" : "12th passed",
   "Residence" : "Agra",
   "eligible" : True,
}
print(list(info2.keys()))

#Accessing key values pairs:-

info3 = {
   "name" : "Garv Kabir",
   "Age" : "20",
   "Skill" : "Programming",
   "Course" : "BCA Plus AIML",
   "Qualification" : "12th passed",
   "Residence" : "Agra",
   "eligible" : True,
}

print(info.items())

#using f-string

for key, values in info.items():
   print(f"The value corresponding to the key {key} is : {values}")

# 




