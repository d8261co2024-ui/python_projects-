class calculator:
    # function to take input from user of Number 
    def get(self):
        self.num1 = float(input("Enter First Number : "))
        self.num2 = float(input("Enter second Number : "))

 

        
    # funtion to perform operstions 
    def cal(self): 

       # input as list 
        print("\nSelect Operation: ") 
        print(" A - Addition \n", "S - Substracton\n" , "M - Multiplication\n", "D - Division\n")

        choices = ["A", "S",
                   "M", "D"]

        # print("\nSelect Operation: ")

        

        self.choice = input("\nEnter Your Choice: ").upper()

        if self.choice  not in choices :
            return " Invalid Choice !! "

        if self.choice == "A" :
            return self.num1+self.num2
        
        elif self.choice == "S"  :
            if self.num1 > self.num2:
                return self.num1 - self.num2
            else:
                print("2nd Number must be smaller than 1st Number !!")
                print("Answer is Negative ")
                return self.num1 - self.num2
            
        elif self.choice == "M":
            return self.num1 * self.num2
        
        elif self.choice == "D":
            if self.num2 != 0 and self.num1 != 0 :
                return self.num1 / self.num2
            else:
                print("Invalid Number !!")
        else:
            print("Something Whent Wrong !!")


c1 = calculator()

c1.get()
print("Answer = ",c1.cal())