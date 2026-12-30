# 1. Variables and Data Types
name = "Rose"
age = 20
mark = 85.5
is_student = True

print("----- Student Details -----")
print("Name:", name)
print("Age:", age)
print("Mark:", mark)
print("Student:", is_student)

# 2. User Input and Type Conversion
num1 = int(input("\nEnter first number: "))
num2 = int(input("Enter second number: "))

print("Addition:", num1 + num2)

# 3. If-Else Condition
if num1 > num2:
    print("First number is greater")
elif num1 < num2:
    print("Second number is greater")
else:
    print("Both numbers are equal")

# 4. For Loop
print("\n----- For Loop -----")
for i in range(1, 6):
    print(i)

# 5. While Loop
print("\n----- While Loop -----")
i = 1
while i <= 5:
    print(i)
    i += 1

# 6. List Operations
print("\n----- List Operations -----")
fruits = ["Apple", "Mango", "Orange"]

fruits.append("Banana")
print("After adding:", fruits)

fruits.remove("Mango")
print("After removing:", fruits)

print("First fruit:", fruits[0])
print("Sorted list:", sorted(fruits))

# 7. String Methods
print("\n----- String Methods -----")
message = " Hello Python "

print("Lowercase:", message.lower())
print("Uppercase:", message.upper())
print("Without spaces:", message.strip())
print("Replace:", message.replace("Python", "World"))
print("Split:", message.split())

print("\nPython Basics Completed Successfully!")
