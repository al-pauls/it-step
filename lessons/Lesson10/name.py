name = input("Как тебя зовут?")
while name != "stop":
    for k in range(50):
        print(name, end = "")
    print ()
    name = input("Введите еще имя или нажмите Enter")
print("Спасибо за игру!")
