class Employee:
    def __init__(self):
        print("Constructor of Empolyee")
    a = 1

class Programmer(Employee):
    def __init__(self):
        print("Constructor of programmer")
    b = 2
    
class manager(Programmer):
    def __init__(self):
        super().__init__()
        print(f"Constructor of Manager")
    c = 3
    
# o =  Employee()
# print(o.a)


# o  = Programmer()
# print(o.a , o.b)

o = manager()
print(o.a , o.b , o.c)