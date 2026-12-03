class student:
    def __init__(self,enroll,sName,branch,marks,per):
        self.enroll=enroll
        self.sName=sName
        self.branch=branch
        self.marks=marks
        self.per=per
    def showStudent(self):
        print("Enrollment No:",self.enroll)
        print("Student Name:",self.sName)
        print("Branch:",self.branch)
        print("Marks:",self.marks)
        print("Percentage:",self.per)

    s=[]
    for i in range(3):
        enroll=input("enter a enroll")
        sName=input("enter a name")
        branch=input("enter a branch")
        marks=int(input("enter a marks"))
        per=float(input("enter a per"))

    st=s(enroll,sName,branch,marks,per)
    s.append(st)
    for i in s:
       i.showStudent()


    


    
