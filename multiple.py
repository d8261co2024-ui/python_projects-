# In multiple Inheritance the Subclass Inherits from two or more Parent classes


class main:
    def head(self):
        print("Im Main class")

class main2 :
    def sub1(self):
        print("Im second class")

class main3 (main, main2):
    def sub2(self):
        print("Im third class")
        

m = main3()

m.head()

m.sub1()

m.sub2()

# object of each must be created by skiping the main base class 