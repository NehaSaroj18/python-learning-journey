
class Employee:
    company = "ITC"

    def show(self):
        print(f"The name of the Employee is {self.name} and the salary is {self.salary}")


class Coder:
    language = "Python"

    def printLanguages(self):
        print(f"Out of all the languages, here is your language: {self.language}")


# Multiple Inheritance
class Programmer(Employee, Coder):
    company = "ITC Infotech"

    def showlanguage(self):
        print(f"The company is {self.company} and he is good with {self.language} language")


b = Programmer()
b.name = "Neha"
b.salary = 50000

b.show()
b.printLanguages()
b.showlanguage()

print(Employee.company, b.company)
