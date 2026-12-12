import random

number = random.randint(1, 100)
count = 0

while True:
    guess = int(input("Guess a number between 1 and 100: "))
    count += 1

    if guess > number:
        print("Try Again! You guessed too high")

    elif guess < number:
        print("Try Again! You guessed too small")

    else:
        print("Congratulations!")
        print("Your attempts:", count)
        break