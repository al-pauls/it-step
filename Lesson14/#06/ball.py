class Ball:

    def __init__(self, color, size , direction):
        self.color = color
        self.size = size
        self.direction = direction

    def bounce(self):
        if self.direction == "вниз":
            self.direction = "вверх"
        elif self.direction == "вверх":
            self.direction = "вниз"

my_ball = Ball("красный","маленький","вниз")
print("Я только что создал мяч.")

input()

print("Размер моего мяча: ", my_ball.size)
print("цвет моего мяча: ", my_ball.color)
print("мой мяч движется: ", my_ball.direction)

input()

print("Сейчас я поменяю направление движения мяча. ")
my_ball.bounce()
print("Теперь мяч движется: ", my_ball.direction)

input()

his_ball = Ball("зеленый","большой","вверх")
print("Он только что создал мяч.")

input()

print("Размер его мяча: ", his_ball.size)
print("цвет его мяча: ", his_ball.color)
print("его мяч движется: ", his_ball.direction)

input()

print("Сейчас он поменяет направление движения мяча. ")
my_ball.bounce()
print("Теперь мяч движется: ", my_ball.direction)