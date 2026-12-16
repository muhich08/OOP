# класс это структура данных которая служит для описания обьектов
class Person:
    name: str = "Asan"  # свойства -> атрибут
    age: int = 25  # свойства -> атрибут

    def sleep(self):  # поведение -> метод
        print(f"{self.name} спить")

    def run(self):
        print(f'{self.name} running')


person_1 = Person()  # first object
print(person_1.name)
print(person_1.age)
person_1.sleep()
person_1.run()

person_2 = Person()  # second object
person_2.name = "asan"
person_2.age = 24
print(person_2.name)
print(person_2.age)
person_2.sleep()
person_2.run()
