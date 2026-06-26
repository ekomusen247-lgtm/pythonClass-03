from ekom_car import Car

car_1 = Car("chevy","corvette",2026,"blue")
car_2 = Car("ford","mustang",2026,"red")

print(car_1.make)
print(car_1.model)
print(car_1.year)
print(car_1.color) 


car_1.drive()
car_2.stop()