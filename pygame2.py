user_number = []

while len(user_number) < 5:
    user_input = int(input("Enter a number 1 to 5: "))

    if user_input == 0:
        break
    elif user_input < 1 or user_input > 5:
        print(user_input, "Invalid number")
    elif user_input in user_number:
        print(user_input, "Already exist. try another")
    else:
        user_number.append(user_input)

print(user_number)
