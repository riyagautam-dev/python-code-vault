a = ["A", "B", "C"]

it = iter(a)#ya it=open("nextconcept.py") bhi use kar sakte ho

print(next(it))   # A
print(next(it))   # B
print(next(it))   # C
print(next(it))   # 
#output
#A
#B
#C
#Traceback (most recent call last):
#...
#StopIteration