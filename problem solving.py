# Question 1:
# Write a program to find the largest number in a list.

numbers = [10, 25, 5, 40, 15]

largest = numbers[0]

for num in numbers:
    if num > largest:
        largest = num

print("Largest:", largest)


# Question 2:
# Write a program to find the smallest number in a list.

numbers = [10, 25, 5, 40, 15]

smallest = numbers[0]

for num in numbers:
    if num < smallest:
        smallest = num

print("Smallest:", smallest)


# Question 3:
# Count how many even numbers are present in a list.

numbers = [1, 2, 4, 7, 8, 10]

count = 0

for num in numbers:
    if num % 2 == 0:
        count += 1

print("Even numbers:", count)


# Question 4:
# Count the number of vowels in a string.

text = "hello world"

count = 0

for char in text:
    if char in "aeiou":
        count += 1

print("Vowels:", count)


# Question 5:
# Check whether a number is even or odd.

number = 7

if number % 2 == 0:
    print("Even")
else:
    print("Odd")


# Question 6:
# Check whether a number is positive, negative, or zero.

number = -5

if number > 0:
    print("Positive")
elif number < 0:
    print("Negative")
else:
    print("Zero")


# Question 7:
# Find the sum of all numbers in a list.

numbers = [10, 20, 30, 40]

total = 0

for num in numbers:
    total += num

print("Sum:", total)


# Question 8:
# Reverse a string without using a built-in reverse function.

text = "Python"

reverse = ""

for char in text:
    reverse = char + reverse

print(reverse)


# Question 9:
# Find the length of a list without using len().

numbers = [10, 20, 30, 40]

count = 0

for num in numbers:
    count += 1

print("Length:", count)


# Question 10:
# Check whether a given number exists in a list.

numbers = [10, 20, 30, 40]

search = 30

if search in numbers:
    print("Number found")
else:
    print("Number not found")


# ============================================================
# DATA STRUCTURES
# ============================================================

# Question 11:
# Create a list and insert three elements into it.

numbers = []

numbers.append(10)
numbers.append(20)
numbers.append(30)

print(numbers)


# Question 12:
# Remove a given element from a list.

numbers = [10, 20, 30, 40]

numbers.remove(30)

print(numbers)


# Question 13:
# Find the first and last element of a list.

numbers = [10, 20, 30, 40]

print("First:", numbers[0])
print("Last:", numbers[-1])


# Question 14:
# Count how many times a given element appears in a list.

numbers = [10, 20, 10, 30, 10, 40]

search = 10
count = 0

for num in numbers:
    if num == search:
        count += 1

print("Occurrences:", count)


# Question 15:
# Implement a stack using a list.

stack = []

stack.append(10)
stack.append(20)
stack.append(30)

print(stack)


# Question 16:
# Perform push and pop operations on a stack.
# Stack follows LIFO: Last In, First Out.

stack = []

stack.append(10)
stack.append(20)
stack.append(30)

print("Stack:", stack)

removed = stack.pop()

print("Removed:", removed)
print("Stack:", stack)


# Question 17:
# Implement a queue using a list.

queue = []

queue.append(10)
queue.append(20)
queue.append(30)

print(queue)


# Question 18:
# Perform enqueue and dequeue operations on a queue.
# Queue follows FIFO: First In, First Out.

queue = []

queue.append(10)
queue.append(20)
queue.append(30)

print("Queue:", queue)

removed = queue.pop(0)

print("Removed:", removed)
print("Queue:", queue)


# ============================================================
# OOP
# ============================================================

# Question 19:
# Create a Student class with name and age,
# and display the student's information.

class Student:

    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display(self):
        print("Name:", self.name)
        print("Age:", self.age)
student = Student("Ali", 20)
student.display()


# Question 20:
# Create a Car class with brand and model,
# and create an object of the class.

class Car:

    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def display(self):
        print("Brand:", self.brand)
        print("Model:", self.model)
car = Car("Toyota", "Corolla")
car.display()


# Question 21:
# Create a Calculator class with add(), subtract(),
# and multiply() methods.

class Calculator:

    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b
calc = Calculator()

print(calc.add(10, 5))
print(calc.subtract(10, 5))
print(calc.multiply(10, 5))


# Question 22:
# Create an Employee class with name and salary,
# and display the information.

class Employee:
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary

    def display(self):
        print("Name:", self.name)
        print("Salary:", self.salary)
employee = Employee("Ahmed", 50000)
employee.display()


# Question 23:
# Create an Animal class with a sound() method
# and a Dog class that overrides the method.

class Animal:
    def sound(self):
        print("Animal makes a sound")

class Dog(Animal):
    def sound(self):
        print("Dog barks")
dog = Dog()
dog.sound()


# Question 24:
# Create a BankAccount class with deposit(),
# withdraw(), and balance attributes.

class BankAccount:

    def __init__(self, balance):
        self.balance = balance

    def deposit(self, amount):
        self.balance += amount

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
        else:
            print("Insufficient balance")
account = BankAccount(10000)
account.deposit(2000)
account.withdraw(3000)
print("Balance:", account.balance)