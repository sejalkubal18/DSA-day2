# mylist =["sejal","prerana","siddhi","nutan","sneha" ,60.52,"sejal"]
# print(mylist)
# print(type(mylist))
# print(mylist[0])
# print(mylist[1])
# print(mylist[2])
# print(mylist[-1])
# print(mylist[2:5])
# print(mylist[:5])
# print(mylist[1:])
# print(mylist[1:7:2])
# print(mylist[:])
# print(mylist[::-1])


# mylist[2]="gayatri"
# print(mylist)


# if "nutan" in mylist:
#     print("yes nutan is present")
# else:
#     print("no nutan is not  present ")


# mylist.append("mitali")
# print(mylist)


# mylist.insert(1,"abc")
# print(mylist)


# mylist.remove("nutan")
# print(mylist)


# newlist=mylist.copy()
# print("newlist :",newlist)


# mylist=[['sejal','kubal'],[85.56],[440022,"ab"]]
# print("example of multidimentional list")
# print(mylist)
# #print(mylist[row][col])
# print(mylist[0][0])
# print(mylist[0][1])
# print(mylist[1][0])
# print(mylist[2][0])
# print(mylist[2][1])



# list1=["sejal","kubal"]
# print(list1*2)

# list2=[50,25,50]
# print(list1+list2)


# list2=[50,25,50]
# del list2[2]
# # del list2
# print(list2)


# list2=[50,25,50]
# list2.clear()
# print(list2)



# #list constructor

# name="sejal" #str
# print(name)
# myname=list(name)#typecasting
# print(myname)
# #we use list constructor



# mylist=[15,47,74,21]
# mylist.reverse()
# print(mylist)


# #sorting example
# mylist=[44,22,77,0,9,88]
# mylist.sort()#
# mylist.sort(reverse=True)
# print(mylist)



# #alising
# mylist=[44,22,77,0,9,88]
# newlist=mylist
# print(id(mylist))
# print(id(newlist))
# mylist[0]="sejal"
# print(mylist)
# print(newlist)



# arr=[[1,2,3,4],
#      [4,5,6,7],
#      [8,9,10,11],
#      [12,13,14,15]]
# for i in range(0,4):
#     print(arr[i].pop())


arr=[1,2,3,4,5,6]
for i in range(1,6):
    arr[i-1]=arr[i]
for i in range(0,6):
    print(arr[i], end="")