
class Employee:
    counter_employee = 0
    counter_managers = 0
    counter_developers = 0

    def __init__(self, name, id):
        
        self.name = name

        def check(id):
            x = True
            for i in range(len(id)):
                if i > 0 and id[i] not in ["0","1","2","3","4","5","6","7","8","9"]:
                    x = False
                    break
            return x

        if (id[0] not in ["M","D"]) or (len(id) != 4) or (check(id) == False):
            raise ValueError("id format is not correct!")
        else:
            self.id = id
        Employee.counter_employee += 1


class Managers(Employee):
    def __init__(self, name, id):
        if id[0] != "M":
            raise ValueError("Managers id must be started by M")
        super().__init__(name, id)
        Employee.counter_managers += 1

    def get_name(self):
        return self.name

    def salary(self):
        return "4000$"
    
    def info(self):
        print(f"Name = {self.name} , ID = {self.id} , Salary = {self.salary()}")
    
 
class Developers(Employee):
    def __init__(self, name, id):
        if id[0] != "D":
            raise ValueError("Developers id must started by D")
        super().__init__(name, id)
        Employee.counter_developers += 1

    def get_name(self):
        return self.name

    def salary(self):
        return f"{ 160 * 25 }$"
    
    def info(self):
        print(f"Name = {self.name} , ID = {self.id} , Salary = {self.salary()}")
    

    
a = Managers("ali", "M023")
r = Developers("yousef", "D183")
m = Developers("iliya", "D109")




