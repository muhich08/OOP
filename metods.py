# __init__ -> канструктор класса


class Car:
    def __init__(self, model, year):# model = lexus, year = 2020
        self.model = model
        self.year = year

car = Car(model="lexus", year=2020)
print(car.model)
print(car.year)

car_1 = Car("BMV", 2020)
print(car_1.model)
print(car_1.year)

