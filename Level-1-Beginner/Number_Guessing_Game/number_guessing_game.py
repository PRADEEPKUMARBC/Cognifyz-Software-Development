import random

secret_number = random.randint(1, 10)

print("-" * 40)
print("WELCOME TO NUMBER GUESSING GAME")
print("-" * 40)

attempts = 7

print("I Give a secret number between 1 to 10")
print("You have 7 attwmpts to guess it")


while attempts > 0:
    guess = int(input("Enter the number for guess : "))

    if guess > secret_number:
        print("Your guess is too high")
    elif guess < secret_number:
        print("Your guess is too low")
    else:
        print("Congratulations! You guessed the number correctly.")
        break
    
    attempts -= 1
    print(f"You have {attempts} attempts left.")
print(f"The secret number is {secret_number}")
print("-" * 40)