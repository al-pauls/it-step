class Dog:
    """Простая модель собаки"""
    def __init__(self, name, age, breed):
        self.name = name
        self.age = age
        self.breed = breed
        
    def sit(self):
        print(self.name, "сейчас сидит.")

    def roll(self):
        print(self.name, "перекатывается!")

    def bark(self):
        print(self.name, "лает!")

    def jamp(self):
        print(self.name, "прыгает!")

my_dog = Dog("Джек", 6, "Овчарка")
print("Мою собаку зовут ",my_dog.name)
print("Моей собаке ",my_dog.age," лет.")
print("Порода моей собаки -",my_dog.breed)
my_dog.sit()
my_dog.roll()
my_dog.bark()
my_dog.jamp()

input()

your_dog = Dog("Люси", 5, "Йоркширский терьер")
print("Твою собаку зовут ",your_dog.name)
print("Твоей собаке ",your_dog.age," лет.")
print("Порода твоей собаки -",your_dog.breed)
your_dog.sit()
your_dog.roll()
your_dog.bark()
your_dog.jamp()