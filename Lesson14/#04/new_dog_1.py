class Dog:
    """Простая модель собаки"""

    def __init__(self, name, age, breed, color, character):
        self.name = name
        self.age = age
        self.breed = breed
        self.color = color
        self.character = character

    def sit(self):
        print(self.name, "сейчас сидит.")

    def roll(self):
        print(self.name, "перекатывается!")

    def bark(self):
        print(self.name, "лает!")

    def jamp(self):
        print(self.name, "прыгает!")

    def play(self):
        print(self.name, "играет!")


my_dog = Dog("Джек", 6, "Овчарка", "черный", "веселый")
print("Мою собаку зовут ", my_dog.name)
print("Моей собаке ", my_dog.age, " лет.")
print("Порода моей собаки -", my_dog.breed)
print("Окрас моей собаки -", my_dog.color)
print("характер у моей собаки -", my_dog.character)
my_dog.sit()
my_dog.roll()
my_dog.bark()
my_dog.jamp()
my_dog.play()

input()

your_dog = Dog("Люси", 5, "Йоркширский терьер", "синевато-стальной", "веселый")
print("Твою собаку зовут ", your_dog.name)
print("Твоей собаке ", your_dog.age, " лет.")
print("Порода твоей собаки -", your_dog.breed)
print("Окрас твоей собаки -", your_dog.color)
print("характер у твоей собаки -", your_dog.character)
your_dog.sit()
your_dog.roll()
your_dog.bark()
your_dog.jamp()
your_dog.play()
