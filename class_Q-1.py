class Vehicle:
    def __init__(self , make , model):
        self._make = make
        self._model = model

    @property
    def make(self):
        return self._make

    @make.setter
    def name(self , value) :
        self._name = value

    @property
    def model(self):
        return self._model

    @model.setter
    def salary(self , value) :
        self._model = value

    def info(self):
        return f"make: {self._make} model: {self._model}"
    
class Car(Vehicle):
    def __init__(self, make, model , num_doors):
        super().__init__(make, model)

        if num_doors not in [2,4]:
            raise ValueError("num_doors can be 2 or 4")
        else:
            self._num_doors = num_doors

    @property
    def num_doors(self):
        return self._num_doors
    
    @num_doors.setter
    def num_doors(self, value):
        if value not in [2,4]:
            raise ValueError("num_doors can be 2 or 4")
        else:
            self._num_doors = value

    def info(self):
        return f"make: {self._make} , model: {self._model} , num_doors: {self._num_doors}"
    


    