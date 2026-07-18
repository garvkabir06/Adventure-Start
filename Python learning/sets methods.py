# #isdisjoint() returns false if any elements are same in both sets
c = {"New York", "London", "Agra", "Paris"}
C1 = {"Kashmir", "Tokyo", "New York", "Delhi"}
print(c.isdisjoint(C1))

# #issuperset() is one set contains another complete set that returns true 
C = {1,2,3,4,5}
C1 = {1,2}
print(C.issuperset(C1))

# #issubset() checks if a set fitting in another set or not
C = {5,4,3,2,1}
C1 = {1,2,3,4,5}
print(C.issubset(C1))

# #Add() it adds a single item to a set
C1 = {1,2,3,4,5,6}
C1.add(89)
print(C1)

# #update() adds more then one items
Z = {3,2,4,1,5}
Z1 = {7,8,9}
Z.update(Z1)
print(Z)

# #removing items from set
Z.remove(4)
print(Z)

# #pop() remove last element of the set but we dont know which item gets poped as sets are unordered
Value = {"Agra","Garv", "19", "BCA plus AIML", "Sharda university"}
unknown = Value.pop()
print(Value)
print(unknown)

# #del keyword deletes entire set
Keys = {"Address", "Name", "Age", "Course", "College"}
del Keys
print(Keys)

#clear() it makes set empty but dont delete the variable name
info = {"Garv", "Kabir", "Divyanshu"}
info.clear()
print(info)

# Check if the item is exist in set or not
info = {"Garv", "Kabir", "Divyanshu", "Naman"}
if "Garv" in info:
    print("Garv is present in set")
else:
    print("False")


