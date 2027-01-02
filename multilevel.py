# When a class inherits from another child class, 
# creating multiple levels of inheritance, it is called multilevel inheritance.

class A:
    def a (self) :
        print("IM level 1")

class B (A):
    def b(self):
        print("IM level 2")

class C (B):
    def c(self):
        print("Im level 3")

class D (C):
    def d(self):
        print("Im level 4")

obj = D()

obj.a()
obj.b()
obj.c()
obj.d()