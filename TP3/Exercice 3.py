import random

mystery = random.randint(0, 100)

print("Number selected.")
print("The game begins!")

nb_tries = 0
found = False

while not found:
    guess = int(input("Enter your guess : "))
    nb_tries += 1

    if guess < mystery:
        print("Higher.")
    elif guess > mystery:
        print("Lower.")
    else:
        print("CONGRATULATIONS, you won!")
        print("Number of tries :", nb_tries)
        trouve = True
