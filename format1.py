#dictionary and use of format

#dict={"Name":"Nivedita","age":"19","place":"Umadi"}
#print("My name is {Name} i'm {age} year older i'm living in {place}".format_map(dict))


#s="aabbcccd"
#print(s.count("c"))

#removing dublication
"""s="aabbcccd"
f=" "
for i in s:
 if i not in f:
     f=f+i
print(f)"""

#space removal
"""s="aa bc e"
f=" "
print(s.replace(' ',''))

s="aa bc e"
for i in s:
 s.replace(' ','')"""



 #reverse string
"""s="abcd"
a=s[::-1]
print(a)"""

#strip
"""s=" abcd "
print(s.strip())
#print(s.lstrip)....left strip to remove left space

#z fill
s="abcd"
print(s.zfill(10))

# rjust/ljust
s="abcd"
print(s.rjust(10,'@'))

#classwork
s="Nivedita"
print(s.ljust(15,'*'))

s="Nivedita"
print(s.rjust(15,'*'))

#s="R001"
#print(s.zfill(1))"""


"""a =input("enter the 1st name:")
b =input("enter the 2nd name:")
s="89"
p="90"
print(a.ljust(10,' '),end="")
print(s.rjust(10,' '))
print(b.ljust(10,' '),end="")
print(p.rjust(10,' '))



a =input("enter the name:")
for i in range(1,10):
          print(a.zfill(5) , end="") 
          print(i)"""




#replace
s="Nivedita  Nivedita Nivedita  Namita Anjali"
s=s.replace("Nivedita","Radha",2)
print(s)

# #translate  and maketrans
s=str.maketrans("aeiou","12345","Edu")
text="Education"
print(text.translate(s))


text = "A\tB\tC"
print(text.expandtabs(1))

# text = "shital"
# print(text.encode())

# text= "123"
# print(text.isprintable())

# txt = "~$###123Shital_-+="
# x = txt.isascii()
# print(x)
#The isidentifier() method returns True if the string is a valid identifier, otherwise False.
#A string is considered a valid identifier if it only contains alphanumeric letters (a-z) and (0-9), or underscores (_). A valid identifier cannot start with a number, or contain any spaces.

# a = "MyFolder"
# b = "Demo002"
# c = "2bring"
# d = "my demo"

# print(a.isidentifier())
# print(b.isidentifier())
# print(c.isidentifier())
# print(d.isidentifier())

# s=" 0"
# print(s.isspace())

# s="Shital Sahebrao chavan"
# print(s.istitle())

#The isascii() method returns True if all the characters are ascii characters  (a-z).
# s="89"
# print(s.isascii())