while True:
    num_1 = float(input("Enter first number: "))
    operator = input("Enter operator (+, -, *, /): ")
    num_2 = float(input("Enter second number: "))

    if operator == "+":
        print(num_1 + num_2)

    elif operator == "-":
        print(num_1 - num_2)

    elif operator == "*":
        print(num_1 * num_2)

    elif operator == "/":
        if num_2 != 0:
            print(num_1 / num_2)
        else:
            print("Cannot divide by zero!")

    else:
        print("Invalid operator")

    choice = input("Type exit to quit or press Enter to continue: ")

    if choice == "exit":
        break
