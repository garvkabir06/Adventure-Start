#union() combine two sets and update too
set1 = {1,2,3,4,5}
set2 = {6,7,8,9}
print(set1.union(set2))
print(set1, set2)
set1.update(set2)
print(set1, set2)

# intersection() it returns only common elements in both sets
S1 = {1,6,8,9,2,3,4,5}
S2 = {6,7,8,9}
S1.intersection_update(S2)
print(S1, S2)

# Symmetric difference() it returns non common elements
S = {1,6,8,9,2,3,4,5}
S1 = {6,7,8,9}
S2 = S.symmetric_difference(S1)
print(S2)

# Difference() it returns elements from the first set that are not in the second set
C1= {1,6,8,9,2,3,4,5}
S1 = {6,7,8,9}
Z = C1.difference(S1)
print(Z)