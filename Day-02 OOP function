"""
Day 02 - OOP and Function Practice
Topics: classes, objects, constructors, instance/static variables,
static methods, instance attributes, return values and function arguments.
"""

# 1. Class, object, method and class attribute
class New:
    x = 10

    def display(self):
        print("Hello Python")


obj = New()
obj.display()
print("Class variable:", obj.x)


# 2. Constructor
class NewClass:
    def __init__(self):
        print("Constructor is called when an object is created")

    def show(self):
        print("Welcome to class-level programming")


obj1 = NewClass()
obj1.show()


# 3. Constructor with parameters
class Hod:
    def __init__(self, name, mobile_no, email_id):
        self.name = name
        self.mobile_no = mobile_no
        self.email_id = email_id

    def show(self):
        print("Name:", self.name)
        print("Mobile number:", self.mobile_no)
        print("Email:", self.email_id)


hod = Hod("Arjun", "20202020", "example@email.com")
hod.show()


# 4. Instance variables: each object has its own value
class InstanceExample:
    def __init__(self):
        self.a = 10


obj1 = InstanceExample()
obj2 = InstanceExample()
obj3 = InstanceExample()

obj1.a = 20
print("Instance values:", obj1.a, obj2.a, obj3.a)


# 5. Static/class variable: shared through the class
class StaticExample:
    a = 10

    def __init__(self):
        self.name = "Anshika"


first = StaticExample()
second = StaticExample()
third = StaticExample()

StaticExample.a = 50
print("Static variable:", first.a, second.a, third.a)


# 6. Class variable and instance variable together
class College:
    college_name = "Modern College"

    def __init__(self, student_name):
        self.student_name = student_name


principal = College("Prashant")
teacher = College("Ashish")
accountant = College("Manasvi")

print(principal.college_name, principal.student_name)
print(teacher.college_name, teacher.student_name)
print(accountant.college_name, accountant.student_name)

College.college_name = "Updated College"
principal.student_name = "Anshika"

print("After updating:")
print(principal.college_name, principal.student_name)
print(teacher.college_name, teacher.student_name)
print(accountant.college_name, accountant.student_name)


# 7. Static methods
class Student:
    @staticmethod
    def get_personal_detail(first_name, last_name):
        print("Personal details:", first_name, last_name)

    @staticmethod
    def contact_detail(mobile_no, roll_no):
        print("Contact details:", mobile_no, roll_no)


Student.get_personal_detail("Anshika", "Gupta")
Student.contact_detail("9876543210", 1001)


# 8. Adding instance attributes through an object
class StudentDetails:
    def __init__(self):
        self.student_name = "Manasvi"
        self.roll_no = 101


student = StudentDetails()
student.mobile_no = "9876543210"
student.branch = "CS"
del student.mobile_no
print("Object attributes:", student.__dict__)


# 9. Returning multiple values from a function
def arithmetic(value1, value2):
    addition = value1 + value2
    subtraction = value1 - value2
    multiplication = value1 * value2
    division = value1 / value2
    return addition, subtraction, multiplication, division


print("Arithmetic results:", arithmetic(10, 2))


# 10. Types of function arguments
# Positional arguments
def information(first_name, last_name):
    print(first_name, last_name)


information("Anshika", "Gupta")

# Keyword arguments
information(last_name="Gupta", first_name="Anshika")

# Default argument
def city_name(city="Nashik"):
    print(city)


city_name("Mumbai")
city_name("Pune")
city_name()

# Variable-length positional arguments
def city_names(*names):
    print(names)


city_names("Pune", "Mumbai", "Amravati", "Nagpur")


# 11. Weekend or working day
day = "Sunday"
if day.strip().lower() in ("saturday", "sunday"):
    print("Weekend")
else:
    print("Working day")


# 12. Calculate currency notes
amount = 187
print("Currency notes for", amount)
for note in (100, 50, 20, 10, 5, 2, 1):
    count = amount // note
    if count:
        print(f"{note} notes = {count}")
    amount %= note


# 13. String case methods
text = "Python is a High level programming Language"
print(text.lower())
print(text.upper())
print(text.swapcase())
print(text.title())
print(text.capitalize())


# 14. Check whether one character is uppercase, lowercase, digit or special
character = "@"
if len(character) != 1:
    print("Enter only one character")
elif character.islower():
    print("Lowercase")
elif character.isupper():
    print("Uppercase")
elif character.isdigit():
    print("Digit")
else:
    print("Special character")
