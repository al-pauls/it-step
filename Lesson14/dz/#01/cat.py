class Cat:

    def __init__(self, age , name, color, action):
        self.age = age
        self.name = name
        self.color = color
        self.action = action

    def activity(self):
        if self.action == "ест":
            self.action = "спит"
        elif self.action == "спит":
            self.action = "ест"
        elif self.action == "ест":
            self.action = "спит"

my_cat = Cat("2","Ника","рыжий", "спит")
print("У меня есть кошка.")

input()

print("имя моей кошки: ", my_cat.name)
print(" моей кошки: ", my_cat.age, "лет")
print("цвет моей кошки: ", my_cat.color)
print("моя кошка  движется: ", my_cat.action)

input()

print("Сейчас кошка изменит действие. ")
my_cat.activity()
print("Теперь кошка делает: ", my_cat.action)

