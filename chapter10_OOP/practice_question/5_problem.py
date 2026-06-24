# Write a Class ‘Train’ which has methods to book a ticket, get status (no of seats) 
# and get fare information of train running under Indian Railways. 
from random import randint

class Train:
    def book(self , trainNo , fro, to):
        print(f"Ticket is booked in train no :{trainNo} from {fro} to {to} ")
        pass 
    
    def getstatus(self , trainNo):
        pass
    
    def getFare(self,trainNo , fro , to):
        print(f"Ticket fare in train no : {trainNo} from {fro} to {to} is {randint(222,555)}")
        pass
    
    