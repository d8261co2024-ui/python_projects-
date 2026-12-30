class Train :
     def get_details(self):

        self.train_no = int(input("Enter Train Number: "))
        self.train_name = input("Enter Train Name: ")
        self.source = input("Enter Source Station: ")
        self.destination = input("Enter Destination Station: ")
        self.seats = int(input("Enter Available Seats: "))
        self.fare = float(input("Enter Ticket Fare: "))

     def get_status(self):

        print("\n----- Ticket Status -----")

        if self.seats > 0:
            print("Seats Available:", self.seats)
        else:
            print("Sorry! No Seats Available.")

 # Method to get fare information
     def get_fare(self):

        print("\n----- Fare Information -----")
        print("Train Name:", self.train_name)
        print("Train Number:", self.train_no)
        print("Ticket Fare: Rs.", self.fare)

    # Method to display complete information
     def display(self):
        
        print("\n===== Train Information =====")
        print("Train Number:", self.train_no)
        print("Train Name:", self.train_name)
        print("Source:", self.source)
        print("Destination:", self.destination)
        print("Available Seats:", self.seats)
        print("Fare: Rs.", self.fare)


# Creating object
t1 =Train()

t1.get_details()
t1.get_status()
t1.get_fare()
t1.display()
