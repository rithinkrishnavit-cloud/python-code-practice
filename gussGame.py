import random

guss_number = random.randint(1, 10)


while True:
    user_input = int(input("Enter a number: "))

    if user_input == guss_number:
        print("your guss is correct. system guss ", guss_number)
    else:
        if guss_number >= user_input:
            print("think high")
        else:
            print("think low")

    if guss_number == user_input:
        break
