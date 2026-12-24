#POLYMORPHISM : same method name but different behavior

class Dog:
    def sound(self):
        print("Dog's sound")

class Cat:
    def sound(self):
        print("Cat's sound")

class Calculator:
    def add(self,a,b):
        return a+b
    def add(self,a,b,c=0):   # to achieve compile time polymorphism, similar behavior use default parameters
        return a+b+c

dog = Dog()
cat = Cat()

dog.sound()
cat.sound()

calculator = Calculator()
print(calculator.add(1,2))

# 1 . compile time polymorphism : method overloading, same method name, different number/type of parameters

# method 1 : add(a,b)
# method 3 : add(a,b,c)
#
# add(2,3) ------> method 1
# add(2,3,10) ----> method 2
#
# this is not supported in python