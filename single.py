# In this single level Inheritance derived class adopts properties from single base class 

# parent class 

class parent :
    def p(self):
        print("Im parent class/ Master class")

# Subclass created by using main class/ Master class 

class child(parent):
    def c(self):
        print("Im Child class/ Sub class")
      
c1= child()

c1.p()
print("")
c1.c()





    # parernt class 
    #     |
    # sub class    