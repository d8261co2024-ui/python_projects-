import math

class cal :
    def num(self):
        self.num = float(input("Enter Number : "))


    def calculation (self)    :
            print(f"Sqare of {self.num} =" , pow(self.num,2))
            print(f"Cube of {self.num}= " , pow(self.num,3))

            if self.num > 0:
                print(f"Sqaure root of {self.num}= ", math.sqrt(self.num))
            else:
                print("NO Sqare root of Negative Number: ")    
    
c1 = cal()

c1.num()
c1.calculation()