# list1=["anija","shital","nivedita","nikita"]
# s="*".join(list1)
# print(s)
# print(type(s))

# s="sknscoe korti pandharpur"
# s=s.rpartition("0")
# print(s)
# print(type(s))

# s="""i am the student at sknscoe.
# i am the engineeer
# i am shital"""
# s=s.splitlines(True)
# print(s)

#1.Split a sentence into words, then join them with "*" between each word.
s="sknscoe pandharpur korti"
a=s.split()
print(a)
b="*".join(a)
print(b)


#2.Split an email "user@gmail.com" into username and domain.

s="user@gmail.com"
a=s.partition("@")
print(a)

#3.Split a paragraph into lines.
s="""My name is Nivedita Pawar. im from Umadi. im in sy"""
a=s.splitlines(True)
print(a)

#4.Convert a list of student names into a comma-separated string.
list1=["shital","nivedita","anija","nikita"]
s=",".join(list1)
print(s)
print(type(s))

# 5.Split "A=B=C=D" from both sides. 
s="A=B=C=D" 
a=s.split('=')
print(a)

