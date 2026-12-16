age=int(input("Enter your age: "))
day=int(input("Enter the day of the week: (sunday=0, monday=1, tuesday=2, wednesday=3, thursday=4, friday=5, saturday=6)"))
price=12 if age>=18 else 8
if day==4:
    price=price-2
print("The ticket price is: $", price)