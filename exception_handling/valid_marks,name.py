class InvalidMarksException(Exception):

    def __init__(self, m):  
        self.msg = m  
class InvalidNameException(Exception):
    def __init__(self, m):  # Constructor
        self.msg = m 

try:
    marks=int(input("Enter your marks: "))
    if marks<0 or marks>100:
        m1=InvalidMarksException("Please enter valid marks between 0 and 100")
        raise m1
    else:
        print("your marks is valid")

   


    name=input("Enter your name:")
    s1=name.replace(" ","")
    if not s1.isalpha():
        n1=InvalidNameException("Please enter a valid name with alphabets only")
        raise n1
    else:
        print("your name is valid")



except InvalidMarksException as e:
    print(e.msg)


except InvalidNameException as e:
    print(e.msg)