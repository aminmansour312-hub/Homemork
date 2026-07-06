class Employee:
    def __init__(self , name , salary):
        self._name = name
        
        if salary < 0:
            raise ValueError("salary can not be negative")
        else:
            self._salary = salary

    @property
    def name(self):
        return self._name

    @name.setter
    def name(self , value) :
        self._name = value

    @property
    def salary(self):
        return self._salary

    @salary.setter
    def salary(self , value) :
        if value < 0:
            raise ValueError("salary can not be negative")
        else:
            self._salary = value
        
    def annual_bonus(self):
        return self._salary / 20
    
class Manager(Employee):
    def __init__(self, name, salary , team_size):
        super().__init__(name, salary)

        if team_size < 0:
            raise ValueError("team_size can not be negative")
        
        else:
            self._team_size = team_size

    @property
    def team_size(self):
        return self._team_size

    @team_size.setter
    def team_size(self , value) :
        if value < 0:
            raise ValueError("team_size can not be negative")
        else:
            self._team_size = value

    def annual_bonus(self):
        return self._salary/10 + 500*self._team_size
    

