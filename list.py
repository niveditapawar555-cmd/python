"""marks=[223.3 ,33.4 ,43.4,432,7,66.7]
print(marks)
print(type(marks))
print(len(marks))
student=["Nivedita",97.7,"Umadi"]
print(student[0])"""

#list methods       adds one element at last
list=[1,2,3]
list.append(5)
print(list)

#sorting
list=[5,2,3]         #['w','e','a']  ["bsdj","hdwn","wwhih"]
print(list.sort())   #for decending print(list.sort(reverse=True))
print(list)

#insert (insert at a particular index)
list=[1,2,3]
list.insert(1,5)
print(list)