number=int(input("Enter a number: "))
for i in range(1,11):
    if i==5:
        continue#continue statement will skip the iteration when i=5

    print(number,"*",i,"=",number*i)
