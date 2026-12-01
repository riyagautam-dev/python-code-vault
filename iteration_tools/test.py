f = open("chai.py")

print(f.readline())   # 1st line
print(f.readline())   # 2nd line
print(f.readline())   # 3rd line
print(f.readline())   # 4th line
f.close()

##############################333
#ekin agar aapko poori file ek saath padhni ho To read() use karo.
f = open("chai.py")
print(f.read())
f.close()