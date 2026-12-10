user_number = []

while True:
    for i in range(5):
        user_input = int(input("Enter a number 1 to 10: "))

        if user_input == 0:
            break
        elif user_input in user_number:
            print("Already exist. try another")
        else:
            user_number.append(user_input)

    print(user_number)
    break
