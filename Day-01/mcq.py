# Python Training - Day 1: List and Dictionary MCQs

# Q1. Slice assignment with a slice whose step is 1.
a = [1, 2, 3, 4, 5, 6, 7, 8, 9]
a[:2] = [10, 20, 30, 40, 50, 60]
print("Q1:", a)  # [10, 20, 30, 40, 50, 60, 3, 4, 5, 6, 7, 8, 9]

# Q2. Reverse a slice using a negative step.
a = [1, 2, 3, 4, 5]
print("Q2:", a[3:0:-1])  # [4, 3, 2]

# Q3. A list is mutable, so changing it inside a function affects the original list.
def func(value, values):
    var = 1
    values[0] = 44

t = 3
v = [1, 2, 3]
func(t, v)
print("Q3:", t, v[0])  # 3 44

# Q4. pop() without an index removes and returns the last element.
arr = [[1, 2, 3, 4], [4, 5, 6, 7], [8, 9, 10, 11], [12, 13, 14, 15]]
for row in arr:
    print("Q4:", row.pop())  # 4, 7, 11, 15

# Q5. A mutable default list is shared between calls.
def f(i, values=[]):
    values.append(i)
    print("Q5:", values)

f(1)
f(2)
f(3)

# Q6. Each element is replaced by the next element; the last value remains unchanged.
arr = [1, 2, 3, 4, 5, 6]
for i in range(1, 6):
    arr[i - 1] = arr[i]
print("Q6:", *arr)  # 2 3 4 5 6 6

# Q7. A tuple can be used as a dictionary key.
a = {(1, 2): 1, (2, 3): 2, (4, 5): 3}
print("Q7:", a[4, 5])  # 3

# Q8. a['a', 'b'] looks for the tuple ('a', 'b') as one key.
a = {'a': 1, 'b': 2, 'c': 3}
try:
    print(a['a', 'b'])
except KeyError:
    print("Q8: KeyError - ('a', 'b') is not a key in the dictionary")

# Q9. Each distinct fruit name becomes a dictionary key.
fruit = {}
def addone(index):
    if index in fruit:
        fruit[index] += 1
    else:
        fruit[index] = 1

addone('Apple')
addone('Banana')
addone('apple')
print("Q9:", fruit, "Number of keys:", len(fruit))  # 3 keys (Apple and apple differ)

# Q10. Integer key 1 and string key '1' are different keys.
arr = {}
arr[1] = 1
arr['1'] = 2
arr[1] += 1
print("Q10 dictionary:", arr)
print("Q10 total:", sum(arr.values()))  # 4

# Q11. Integer 1, string '1', and float 1.1 are different keys.
my_dict = {1: 1, '1': 2, 1.1: 4}
print("Q11 dictionary:", my_dict)
print("Q11 total:", sum(my_dict.values()))  # 7

# Q12. Integer 1 and float 1.0 compare equal and refer to the same dictionary key.
my_dict = {1: 1, '1': 2, 1.0: 4}
print("Q12 dictionary:", my_dict)
print("Q12 total:", sum(my_dict.values()))  # 6

# Q13. Tuple keys with different values are separate dictionary keys.
my_dict = {(1, 2, 4): 8, (4, 2, 1): 10, (1, 2): 12}
print("Q13 total:", sum(my_dict.values()))  # 30
print("Q13 dictionary:", my_dict)

# Q14. sorted() sorts dictionary keys alphabetically.
d = {'c': 97, 'a': 96, 'b': 98}
for key in sorted(d):
    print("Q14:", d[key])  # 96, 98, 97

# Q15. id() returns an identity value for an object (not a portable memory address).
var = 23
pi = 3.14
name = 'Python learner'
status = True
print("Q15 IDs:", id(var), id(pi), id(name), id(status))

# Q16. Equal small integers may share an object identity in Python.
math = 50
chem = 50
phy = 50
english = 60
print("Q16 IDs:", id(math), id(chem), id(phy), id(english))

# Q17. input() returns strings, so + joins the entered text.
print("Q17:", 2 + 2)
print("Q17:", '2' + '2')
a = input("Enter the value of a: ")
b = input("Enter the value of b: ")
print("Q17 concatenation:", a + b)

# Q18. int() converts valid integer strings and truncates a float toward zero.
print("Q18:", int(3.14), int(True), int(False), int("4"))  # 3 1 0 4

# Q19. float() cannot convert a complex number or non-numeric text.
print("Q19:", float(3), float(True), float(False), float(4.22), float("4"))
try:
    print(float(50 + 2j))
except TypeError as error:
    print("Q19 complex conversion:", error)
try:
    print(float("name"))
except ValueError as error:
    print("Q19 text conversion:", error)

# Q20. Convert values to complex numbers; invalid text raises ValueError.
print("Q20:", complex(3), complex(12.5), complex(True), complex(False))
print("Q20:", complex("5"), complex("5.6"), complex(5, -3), complex(True, False))
try:
    print(complex("name"))
except ValueError as error:
    print("Q20 invalid text:", error)

# Q21. bool() is False for zero and empty values; otherwise it is usually True.
for value in [0, 15, 3.14, 0.0, 1 + 2j, 0 + 0j, -1, False, True, "Maithili"]:
    print("Q21:", bool(value))

# Q22. strip() removes whitespace from both ends of the input.
programming = input("Enter your programming name: ").strip()
if programming in ('Python', 'Java', 'cpp'):
    print(programming)
else:
    print("Wrong programming name")

# Q23. == compares list contents; != checks whether contents differ.
x = ['A', 'B', 'C']
y = ['A', 'B', 'C']
z = [1, 2, 3, 4]
print("Q23:", x == y, x == z, x != z)  # True False True

# Q24. Operator precedence and arithmetic.
a, b, c, d = 50, 30, 20, 10
print("Q24:", (a + b) * c / d)
print("Q24:", (a - b) * (c / d))
print("Q24:", a + (b * c) / d)

# Q25. Print multiples of 2.
for i in range(1, 11):
    print("Q25:", i * 2)

# Q26. Print multiples of 2, 3, 4 and 5.
for i in range(1, 11):
    print("Q26:", i * 2, i * 3, i * 4, i * 5)

# Q27. Print tables from 2 to 20 in two groups.
for i in range(1, 11):
    print("Q27:", i * 2, i * 3, i * 4, i * 5)
for j in range(1, 11):
    print("Q27:", j * 11, j * 12, j * 13, j * 14)

# Q28. Print odd numbers from 1 to 9.
for i in range(1, 11, 2):
    print("Q28:", i)

# Q29. Count backwards from 10 to 2.
for i in range(10, 1, -1):
    print("Q29:", i)

# Q30. Calculate total and percentage, then check eligibility.
p1 = int(input("Enter paper 1 marks: "))
p2 = int(input("Enter paper 2 marks: "))
p3 = int(input("Enter paper 3 marks: "))
total = p1 + p2 + p3
percentage = total / 3
print("Total marks:", total)
print("Percentage:", percentage)
gender = input("Enter gender (male/female): ").strip().lower()
if percentage >= 65 and gender == "male":
    print("The candidate is eligible.")
else:
    print("The candidate is not eligible.")
