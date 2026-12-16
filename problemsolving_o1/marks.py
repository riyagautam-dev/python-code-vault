score=int(input("Enter your score: "))
if score>=101:
    print("Invalid score pls try again")
    exit()
    if score>=90:
        grade="A"
    elif score>=80:
        grade="B"
    elif score>=70:
        grade="C"
print("Your grade is:", grade)
