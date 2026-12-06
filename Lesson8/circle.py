import turtle
window = turtle.Screen()
t = turtle.Pen()

t.width(3)
t.color("pink")
for g in range(4):
    t.circle(100)
    t.left(90)
print("Конец цикла")
