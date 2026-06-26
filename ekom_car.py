class Car:
    def __init__(self,make,model,color,year):
        self.make = make
        self.model = model
        self.year = year
        self.color = color

    def drive(self):
        print("this "+self.make+" is driving")

    def stop(self):
        print("this "+self.model+ " is stopped")

         