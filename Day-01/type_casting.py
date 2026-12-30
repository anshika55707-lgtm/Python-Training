# Python Training - Day 1: Type Casting and Basic Python Practice

# type() returns the data type of a value.
var = 23
pi = 3.14
name = 'Python learner'
status = True
print(type(var))
print(type(pi))
print(type(name))
print(type(status))

# int() converts compatible values to integers.
print(int(3.14))
print(int(True))
print(int(False))
print(int("4"))

# float() converts compatible values to floating-point numbers.
print(float(3))
print(float(True))
print(float(False))
print(float(4.22))
print(float("4"))

# complex() converts compatible values to complex numbers.
print(complex(3))
print(complex(3.14))
print(complex(True))
print(complex(False))
print(complex("4.22"))
print(complex("4"))

# bool() converts values to Boolean values.
print(bool(0))
print(bool(15))
print(bool(3.14))
print(bool(0.0))
print(bool(1 + 2j))
print(bool(0 + 0j))

# String methods for removing whitespace.
# rstrip() removes whitespace from the right.
# lstrip() removes whitespace from the left.
# strip() removes whitespace from both ends.
programming = input("Enter your programming name: ")
p_name = programming.strip()

if p_name in ('Python', 'Java', 'Cpp'):
    print(p_name)
else:
    print("Wrong programming name")

# Compare lists using == and !=.
x = ['A', 'B', 'C']
y = ['A', 'B', 'C']
z = [1, 2, 3, 4]
print(x == y)
print(x == z)
print(x != z)

# Arithmetic and operator precedence.
a = 50
b = 30
c = 20
d = 10
print((a + b) * c / d)
print((a - b) * (c / d))
print(a + (b * c) / d)

# Print multiplication tables from 2 to 10.
for i in range(1, 11):
    print(i * 2, i * 3, i * 4, i * 5, i * 6, i * 7, i * 8, i * 9, i * 10)

print()

# Print multiplication tables from 11 to 20.
for j in range(1, 11):
    print(j * 11, j * 12, j * 13, j * 14, j * 15, j * 16, j * 17, j * 18, j * 19, j * 20)

# Calculate total, percentage and eligibility.
p1 = int(input("Enter paper 1 marks: "))
p2 = int(input("Enter paper 2 marks: "))
p3 = int(input("Enter paper 3 marks: "))
total = p1 + p2 + p3
percentage = total / 3
print("Total marks:", total)
print("Percentage:", percentage)
gender = input("Enter gender (M/F): ").strip().upper()

if percentage >= 65 and gender == 'M':
    print("Candidate eligible")
else:
    print("Not eligible")
