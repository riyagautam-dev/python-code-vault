'''print("start")
print("enter the number of x and y")
x=int(input())
y=int(input())
z=x/y
print("devision is",z)
print("end")
'''


#handle exceptions

'''print("start")
print("enter the number of x and y")
x=int(input())
y=int(input())
try:
    z=x/y
    print("devison",z)
except ZeroDivisionError as e:
    print(e) #this is the message by object not by user if we wand to add any message the we can
print("end")
'''


'''
def divide(x,y):
    try:
        z=x/y
        print("devision is",z)
    except ZeroDivisionError as e:
        print(e)
#main
print("start")
divide(10,2)
divide(10,0)
divide(10,5)
divide(79,22)
divide(10,5)
divide(19,2)
'''

'''
s1="hello world"
try:
    for i in range(len(s1)+2):
        print(s1[i])
except IndexError as e:
    print(e)
print("normal termination of program")
'''


#wap to handle division by zero and invalid input exception
'''print("start")

try:
    x=int(input("enter the number of x"))
    y=int(input("enter the number of y"))
    z=x/y
    print("devision is",z)
except ZeroDivisionError as e:
 print(e)
except ValueError as e:
 print(e)
 finally:
    print("end")
'''






