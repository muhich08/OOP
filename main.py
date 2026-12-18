# класс это структура данных которая служит для описания обьектов
# class Person:
#     name: str = "Asan"  # свойства -> атрибут
#     age: int = 25  # свойства -> атрибут
#
#     def sleep(self):  # поведение -> метод
#         print(f"{self.name} спить")
#
#     def run(self):
#         print(f'{self.name} running')
#
#
# person_1 = Person()  # first object
# print(person_1.name)
# print(person_1.age)
# person_1.sleep()
# person_1.run()
#
# person_2 = Person()  # second object
# person_2.name = "asan"
# person_2.age = 24
# print(person_2.name)
# print(person_2.age)
# person_2.sleep()
# person_2.run()

# наследование
# полиморфизм
# инкапсуляция

# PEP8 ->  это руководсто по написанию кода на языке python

# class Point:
#    """класс для представления координат точек на плоскости """
#    x: int = 1
#    y: int = 2
#
#
#
# # getattr(obj, name, [default])
# # hasattr(obj, name)
# # setattr(obj, name value)
# # delattr(obj, name)
#
# p1 = Point()
# p2 = Point()
#
# print(getattr(p1, 'x'))
# print(getattr(p1, 'y'))
# try:
#     print(getattr(p1, 'z'))
# except AttributeError:
#     setattr(p1, 'z', 3)
#
# print(getattr(p1, 'z'))
#
# if not hasattr(p2, 'z'):
#     setattr(p2, 'z', 6)
# print(hasattr(p2, 'z'))
# print(getattr(p2, 'i', 'attribute i not found'))
# delattr(p2, 'z')
# print(hasattr(p2, 'z'))
#
#
# # print(Point.__doc__)
# # print(Point.__name__)
# # print(dir(Point))

class Person:
    address = "Kyrgyzstan"  # атрибут класса
    count = 0  # атрибут класса

    def setup(self, name, surname):
       self.name = name  # атрибут экземпляра self surname = surname # атрибут экземпляра
       self.surname = surname
       Person.count += 1


    def info(self):  # self = obj_1 2usages new *
        print(self.name)
        print(self.surname)
        print(self.address)
        print(self.count)


obj_1 = Person()
obj_2 = Person()

print(obj_1.count)
print(obj_2.count)

obj_1.setup(name="Asan", surname="EmiLov")
obj_2.setup(name="Uson", surname= "Emiloy")
obj_1.info()
print("#" * 20)
