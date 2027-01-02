# When multiple child classes inherit from the same parent class, it is called hierarchical inheritance.

class father:
    def f(self):
        print("Master class")

class mom(father):
    def m(self):
        print("Mom carries properties from father")

class son(father):
    def s(self):
        print("Son carries properties from father")

class daughter(father):
    def d(self):
        print("Daughter carries properties from father")

# object of class mom

m_obj = mom()
m_obj.f()
m_obj.m()

# object of class son
s_obj = son()
s_obj.f()
s_obj.s()
 
# object of class doughter 
d_obj = daughter()
d_obj.f()
d_obj.d()


# 