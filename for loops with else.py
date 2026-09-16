# using else in loop
for i in range (6):
    print(i)
else:
    print("i isnt there")

# after break else will not print
for i in range (15):
    print(i)
    if i == 10:
        break
else:                             #After break this else will not get print
    print("Loop Breaked")