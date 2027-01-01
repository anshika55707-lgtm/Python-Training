# Day 04 - Python Training
# Topics: Method overloading, operator overloading, method overriding,
# super(), constructor overriding, zip(), abstraction, while loops and lists.
# Note: Classroom examples are intentionally kept as written, including examples
# that demonstrate errors or limitations. Many examples remain commented out
# so they can be uncommented and practised individually.

#METHOD OVERLOADING
#In python Method Overloading is not possible.
#if we are trying to declare multiple methods with same name and different argument
#different number of arguments then python will always consider only last method.
# class Arithmetic:
#     def add(self,a):
#         print(a)
#     def add(self,a,b):
#         print(a+b)
#     def add(self,a,b,c):
#         print(a+b+c)
# obj = Arithmetic()
# obj.add(10)
# obj.add(10,20)
# obj.add(1,2,3)

#to handle a overloadedmethod in python
#constructor overloading-it is also not possible in python
#Constructor Overloading
# class Arithmetic:
#     def __init__(self):
#         print("There is no argument")
#     def __init__(self,a):
#             print("Passing one argument")
#     def __init__(self,a,b):
#             print("Passing two argument")

# obj = Arithmetic()
# obj = Arithmetic(10)
# obj = Arithmetic(2,2)

#OPERATOR OVERLOADING
#operator overloading internally implemented by using magic method
# class Deposit:
#     def __init__(self,cash):
#         self.cash = cash
# d1=Deposit(1000)#d1 will create seprate memory
# d2=Deposit(2000)#d2 will create seprate memory

# print(d1 + d2)


#magic method available for every operator To overload any operator
#we have to override that method in our class.the __add__ method
#a magic method which gets called when we add two number
#using the + operator.
# class Deposit:
#     def __init__(self,cash):
#         self.cash = cash
#     def __add__(self,other):
#         return self.cash + other.cash

# d1=Deposit(1000)
# d2=Deposit(2000)
# print("Total cash deposit amount=",d1+d2)

# print('Subject Marks:')
# phy = 50
# chem = 60
# math = 70
# print("physics = {} chemistry={} Math={}".format(phy,chem,math))
# print("physics = {0} chemistry={1} Math={2}" .format(phy,chem,math))
# print("physics = {x} chemistry={y} Math={z}" .format(x=phy,y=chem,z=math))
# total = phy+chem+math
# print("Total Marks",f"{total}")
# print("Roll No=","7".zfill(4))

# n = int(input())
# k = int(input())
# prices = list(map(int, input().split()))

# count = 0

# for i in range(n):
#     for j in range(i+1, n):
#         if abs(prices[i] - prices[j]) == k:
#             count += 1

# print(count)

#Method Overriding
# class Rbi:
#     def homeloan_ROI(self):
#         print("Home Loan Rate of interest =7.57%")
#     def carloan(self):
#             print("car loan Rate of interest =8%")
# class Sbi(Rbi):
#      def homeloan_ROI(self):
#           print("Home loan Rate of interest = 6.5%")
# obj = Sbi()
# obj.homeloan_ROI()
# obj.carloan()
          
#by using super(). method u can accses the parent class method in child class
# class Rbi:
#       def homeLoan_ROI(self):
#           print("home loan rate of interest = 7.5%")
#       def carLoan(self):
#           print("car loan rate of interest = 8%")
# class Sbi(Rbi):
#       def homeLoan_ROI(self):
#           print("home loan rate of interest = 6.5%")
#           super().homeLoan_ROI()
# obj = Sbi()
# obj.homeLoan_ROI()
# obj.carLoan()

#constructor overriding
# class Father:
#     def __init__(self):
#         print("Father:= i am already at breakfast table")

# class Child(Father):
#     def __init__(self):
#         print("Child:= i will be late for breakfast")
# obj = Child()
 
#if we have to access parent constructor then we use super key.
# class Father:
#     def __init__(self):
#         print("Father:= i am already at breakfast table")

# class Child(Father):
#     def __init__(self):
#         print("Child:= i will be late for breakfast")
#         super().__init__()
# obj = Child()

#zip()=you can take multiple function
# for i,j in zip (range(1,6),range(5,0,-1)):
#     if i==3 and j==3:
#         continue
#     print(i," ",j)

# from abc import ABC, abstractmethod

# class Help4code(ABC):  # abstract class

#     @abstractmethod  # decorator
#     def training(self):  # abstract method
#         pass

#     @abstractmethod  # abstract method
#     def placement(self):
#         pass


# class Ashish(Help4code):  # SLH
#     def training(self):
#         print('C, C++, Java')

#     def placement(self):
#         print("Java placement")


# class Ankush(Help4code):
#     def training(self):
#         print("Python | Django")

#     def placement(self):
#         print("Python placement students")
# class Ashish(Help4code):  # SLH
#     def training(self):
#         print('C, C++, Java')

#     def placement(self):
#         print("Java placement")


# class Ankush(Help4code):
#     def training(self):
#         print("Python | Django")

#     def placement(self):
#         print("Python placement students")


# class Prashant(Help4code):
#     def training(self):
#         print("Machine learning")

#     def placement(self):
#         print("Data science placement")

# class Amit(Help4code):
#     def training(self):
#         print("Artificial Intelligence")

#     def placement(self):
#         print("AI placement")


# obj1 = Ashish()
# obj1.training()
# obj1.placement()

# obj2 = Ankush()
# obj2.training()
# obj2.placement()

# obj3 = Prashant()
# obj3.training()
# obj3.placement()

# obj4 = Amit()
# obj4.training()
# obj4.placement()

# from abc import ABC, abstractmethod

# class Irctc(ABC):  # abstract class
#     @abstractmethod
#     def bookTicket(self):  # abstract method
#         pass


# class MakeMyTrip(Irctc):
#     def bookTicket(self):
#         print("    =========================================")
#         print("    Welcome To makemytrip.com")
#         self.source = input("Enter a source station name")
#         self.destination = input("Enter destination name")
#         self.date = input("Enter date")
#         print("    =========================================")


# class GoIbibo(Irctc):
#     def bookTicket(self):
#         print("    Welcome To GOIBIBO")


# class Yatra(Irctc):
#     def bookTicket(self):
#         print("    Welcome To Yatra.com")


# m = MakeMyTrip()
# m.bookTicket()

# g = GoIbibo()
# g.bookTicket()

# y = Yatra()
# y.bookTicket()

#Q WAP to access each charachter of string in forward and backward direction by using while loop?
# s="Learning Python is very easy !!!!"
# n=len(s)
# i=0
# print("Forward direction")
# while i<n:
#     print(s[i],end=' ')
#     i +=1
# print("Backward direction")
# i=-1
# while i>=-n:
#     print(s[i],end=' ')
#     i=i-1
# print(n)

#WAP to accept student name and marks from the keyboard and cretes a dictionary.Also display student marks by taking student name as input?
# n = int(input("Enter the number of students: "))
# d = {}

# for i in range(n):
#     name = input("Enter Student Name: ")
#     marks = input("Enter Student Marks: ")
#     d[name] = marks

# while True:
#     name = input("Enter Student Name to get Marks: ")
#     marks = d.get(name, -1)

#     if marks == -1:
#         print("Student Not Found")
#     else:
#         print("The Marks of", name, "are", marks)

#     option = input("Do you want to find another student marks [Yes|No]: ")

#     if option == "No":
#         break

# print("Thanks for using our application")

# s=input("Enter Some String:")
# i=0
# print("Characters at Even Position:")
# while i< len(s):
#     print(s[i],end=',')
#     i=i+2
# print()
# print("Characters at Odd position:")
# i=1
# while i< len(s):
#     print(s[i],end=',')
#     i=i+2

# arr=[[100,198,333,323],
#      [122,232,221,111],
#      [223,565,245,764]]
# for i in arr:
#     print(max(i))

arr=[[100,198,333,323],
     [122,232,221,111],
     [223,565,245,764]]
newlist=[]
for i in range(3):
    j=0
    max = arr[i][j]
    for j in range(4):
        c_max = arr[i][j]
        if max < c_max:
            max = c_max
    newlist.append(max)
print(newlist)

