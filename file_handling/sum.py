f=open("demo_list.txt","r")
s=f.read().split()
total=0
for i in s:
    total=total+int(i)
print("sum of numbers in file is:",total)
f.close()