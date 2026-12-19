import random

secret = random.randint(1,20)

for i in range(1,6):
    print(f"guess {i}")
    guess = int(input("guess the number : "))
    if guess == secret:
        print("your guess is correct")
        break
    elif guess>secret:
        print("too high")
    elif guess<secret:
        print("too low")

    if i == 5:
        print(f"you lost number was {secret}")
    