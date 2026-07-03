print("hello world")
#arrays
marks=[23,45,65,32,76]
#adding elements to the array
marks.append(78)
print(marks)
marks.insert(1,100)
print(marks)

#removing elemnt from the array
marks.pop()#o(1)
marks.pop(2)#o(n)
print(marks)



#slicing
#time com: o(k)
new=[8999,765,4567,9443,6789]
print(new[0:4])#giving el 0 to 3
print(new[::-1])
print(new[::2])
print(new[0:4:2])