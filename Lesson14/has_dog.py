class Dog:
    """Простая модель собаки"""
    def __init__(self, name, age):
        self.name = name
        self.age = age
        
    def sit(self):
        print(self.name, "сейчас сидит.")

    def roll(self):
        print(self.name, "перекатывается!")

my_dog = Dog("Джек", 6)
print("Мою собаку зовут ",my_dog.name)
print("Моей собаке ",my_dog.age," лет.")
my_dog.sit()
my_dog.roll()

input()

your_dog = Dog("Люси", 5)
print("Твою собаку зовут ",your_dog.name)
print("Твоей собаке ",your_dog.age," лет.")
your_dog.sit()
your_dog.roll()

input()

his_dog = Dog("Бобик", 10)
print("Его собаку зовут ",his_dog.name)
print("Его собаке ",his_dog" лет.")
his_dog.sit(self.name, "сейчас сидит.")
his_dog.roll(self.name, "перекатывается!")
 
