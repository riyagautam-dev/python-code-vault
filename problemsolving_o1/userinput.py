while True:
    User_input=int(input("Enter a number b/w 1 and 10:"))
    if 1<=User_input<=10:
        print("You entered:", User_input)
        break
    else:
        print("Invalid input. Please enter a number between 1 and 10.")