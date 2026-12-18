#parent class
class Employee:
    company = "ITC"
    def show(self):
        print(f"The name of the Empolyee is {self.name} and the salary is {self.salary}")
    

        
#heraitance class
class Programmer(Employee):
     company = "ITC infotech"
     def showlanguage(self):
         print(f"The name is {self.name} and he is good with {self.language} language")
         
a = Employee()
b = Programmer()

print(a.company, b.company) 