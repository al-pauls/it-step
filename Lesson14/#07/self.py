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
his_ball = Ball("зеленый","большой","вверх")
your_ball = Ball("синий","средний","вверх")

print("Мой мяч движется ", my_ball.direction)

input()
print("Меняю направление движения моего мяча. ")
my_ball.bounce()
print("Теперь мой мяч движется: ", my_ball.direction)

input()
print("Его мяч движется", his_ball.direction)

input()
print("Меняю направление движения его мяча.  ")
his_ball.bounce()
print("Теперь его мяч движется: ", his_ball.direction)

input()
print("Твой мяч движется", your_ball.direction)

input()
print("Меняю направление движения твоего мяча.  ")
your_ball.bounce()
print("Теперь твой мяч движется: ", your_ball.direction)