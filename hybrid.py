 # Hybrid Inheritance 
# combination of multiple types of inheritance 

class A :
    def a (self):
        print("Main Class")

class B (A): 
    def b(self):
        print("\t\tSingle Inheritance ")

class D (A):
    def d (self):
        print("Hyrirchy Inheritance ")


# objB= A()

# objB.a()



objB = B()
objB.a()
objB.b()
        
objD = D()

objD.d()



