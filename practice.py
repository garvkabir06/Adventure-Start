a = int(input("Enter the number: "))
print(f"The Table of {a} is: ")

try:
   for i in range (1,11):
    print(f"{a} * {i} = {a * i}")

except ValueError:
    print("Please enter a valid number")
