import random
number = random.randint(1, 100)
print("Компьютер загадал число в диапазоне от 1 до 100")
print("Желаете угадать это число?")
guess = int(input("Введите целое число от 1 до 100"))
while guess != number:
    if guess > number:
        print (guess, "смлишком велико. Попробуйте снова")
    if guess < number :
        print (guess, "слишком мало. Попробуйте снова")
    guess = int(input("Введите целое число от 1 до 100")
print(guess, "- правильное число. Вы угадали!") 
