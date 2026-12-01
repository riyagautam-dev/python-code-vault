
#Python data ko  ek-ek item de sakta hai. Isi process ko iteration kehte hain
#Aur jo object ye kaam karta hai use iterator kehte hain.

#Jo object iterator bana sakta hai iterale kahet hai(list,tuple,dictionary,set ,string).
# loop ka concept Andar se lagbhag ye hota hai.
'''
it=iter(a)

while True:
    try:
        i=next(it)
        print(i)
    except StopIteration:
        break


    d={
"name":"Riya",
"age":20
}
    it=iter(d)

print(next(it))

######################################33333
Iterator ke rules

Ek object iterator tab kehlata hai jab usme do methods hon.

__iter__()

aur

__next__()
Sabse bada advantage

Maan lo list me

10 crore elements

hain.

Agar list use karoge

RAM
↓↓↓↓↓↓↓↓
10 crore elements

Memory bahut lagegi.

Iterator kya karega?

Ek element do
↓

Process karo

↓

Next element do

↓

Process karo

Memory bahut kam lagegi.

Isi wajah se Python me iterators bahut powerful hain.
⭐ Ab ek question (isko solve karoge to iterator crystal clear ho jayega)
Bina run kiye batao:
'''