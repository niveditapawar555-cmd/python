#1)
s="aAabcdefg"
print(s.count("a"))

#3)
s="Python Programming"
f=" "
print(s.replace(' ','_'))
print(s.upper())

#or
s="Python Programming"
for i in s:
 s.replace(' ','_')
print(s.upper())

#4)
s="nivedita pawar"
if s.lower():
 print("yes")
else:
 print("No")
print(s.title())


#5)
s="Welcome*"
print(s.replace('*',''))

#6)
list=["Apple","Banana","Cherry","Dates"]
print(list[0],end=", ")
print(list[1],end=", ")
print(list[2],end=", ")
print(list[3],end=", ")

#8)
dict={"name":"Alice","marks":"89"}
print("name={name} and marks={marks}".format_map(dict))
#or
print("{name}  {marks}".format_map(dict))

#10)
#2)
#12)
s="Email:example@gmail.com"
print(s[6:])
#11)
s="Python is fun to learn"
print(s.split( ))

#13)
s="Education"
v="aeiouAEIOU"

for i in s:
    if i in v:
        print(s.replace('v','*'))
        
#14)
s="Big data is transforming data analytics"
print(s.find("data"))
print(s.rfind("data"))





#15)
a =input("enter the ids:")
for i in range(1,6):
   print(a.ljust(4,'0') , end="") #zfill
   print(i)



