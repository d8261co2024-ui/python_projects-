
n = int (input("Enter Quatity of Programmer: "))

class Programmer():
    def data(self):
       
       self.name = input(f"Enter Name :")
       self.age = int (input("Enter Age:"))
       self.salary = int (input("Enter salary : "))
       self.domain = input("Enter Domain : ")


    def display (self):
        print(f"Name = {self.name}\n")
        print(f"Age = {self.age}\n")
        print(f"Salary = {self.salary}\n")
        print(f"Domain = {self.domain}")

d = Programmer()
for i in range (n):
    print(f"Enter Deatails Of Programmer {i+1}")
    d.data()
    print("=========================================================================\n")


print("Programmer Data: ")

for i in range(n):
    d.display()

print("Data Fatched Successfully 😊")    