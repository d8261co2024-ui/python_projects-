# super is used to acces main class methods in derived class

class main:
    def show(self):
        print("Im 2606")

class sub (main):
    def show(self):
        super().show()
        print("Im Shivraj")

obj= sub()
obj.show()