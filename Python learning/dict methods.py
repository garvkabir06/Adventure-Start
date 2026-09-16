# update()
info2 = {
   "name" : "Garv Kabir",
   "Age" : "20",
   "Skill" : "Programming",
   "Course" : "BCA Plus AIML",
   "Qualification" : "12th passed",
   "Residence" : "Agra",
   "eligible" : True,
}
print(info2)
info2.update({"age" : "20"})
info2.update({"DOB" : "6-09-2006"})
print(info2)

#Removing items from dict
#clear() - info2.clear()
# pop() - info2.pop("Dict END")
# popitem - info2.popitem()
# del() - del info2(Delete_Dictionary)
# del[20]
# print(info2)
