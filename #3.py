import random

number = random.randint(1, 10)

for i in range(3):
    guess = int(input("Вгадай число від 1 до 10: "))
    if guess == number:
        print("Ти вгадав!")
        break
    elif guess > number:
        print("Менше")
    else:
        print("Більше")
else:
    print("Ти програв. Було число:", number)