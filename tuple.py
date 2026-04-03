# mytuple=("sejal","prerana","siddhi","nutan","sneha" ,60.52,"sapana")
# print(mytuple)
# print(type(mytuple))
# # mytuple[2]="sumit"
# # print(mytuple)

# init_tuple =()
# print(init_tuple.__len__())
# print(type(init_tuple))   o/p:0

# init_tuple_a='a','b'
# init_tuple_b=('a','b')
# print(init_tuple_a == init_tuple_b)
# print(id(init_tuple_a))
# print(id(init_tuple_b))  #o/p:True


# init_tuple_a='1','2'
# init_tuple_b='3','4'
# print(init_tuple_a + init_tuple_b)   #o/p:('1', '2', '3', '4')

# init_tuple= ('python',) *3
# print(type(init_tuple))
# print(init_tuple)


# init_tuple= (1,) *3
# init_tuple[0] = 2
# print(init_tuple)   #'tuple' object does not support item assignment


# init_tuple = ((1,2),) * 7
# print(len(init_tuple[3:8]))  #o/p:4

# name=[4,2,5,6,8,2]
# for i in name:
#     print(i)   



# A=[4,0,2,5,0,1]

# for i in A:
#     if i==0:
#         A.remove(i)
#         A.append(i)
# print(A)  #o/p: B=[4,2,5,1,0,0]



# A=[1,2,2,3,4,4,5]

# B=[]
# for i in A:
#     if i not in B:
#         B.append(i)
# print(A) 
# print(B)


# A=[1,2,3]
# B=[2,3,4]
# C=[3,4,5]

# for i in A:
#     if i in B and i in C:
#         print(i)


# n= int(input("enter size of array"))
# arr=[]
# for i in range(n):
#     val = int(input("enter the value"))
#     arr.append(val)
# sum=0
# print(arr)
# for i in range(n):
#     if i+1 in range(n):
#         sum =abs(arr[i]-arr[i+1])
# print(sum)




# for i in range(1,5):
#     if i== 3:
#         break
#     print(i)


# for i in range(1,6):
#     if i== 3:
#         continue
#     print(i)


 
# for i in range(1,6):
#     if i== 3:
#         continue
#     print(i,6-i)

# for i, j in zip(range (1,6),range(5,0,-1)):
#     if i==3 and j==3:
#         continue
#     print(i," ",j)
    


# a = "sejal*is*a*good*programmer"
# count=a.count("*")
# n= len(a)
# print(n)
# result="*"*count +a.replace("*","")
# print(result)

# name = "sejal*is*a*good*programmer"
# newname=""
# val=""
# for i in name:
#     if i !="*":
#         newname +=i
#     else:
#         val+=i
# print(newname)
# print(str(val+newname))
    
    
# a=50
# b=30
# c=20
# d=10
# print(a+b*c/d)
# print((a-b)*(c/d))
# print(a+(b*c)/d)



# x=['A','B','C','D']
# y=['A','B','C','D']
# z=[1,2,3,4]
# print(x==y)
# print(x==z)
# print(x !=z)
# print(id(x))
# print(id(y))
# print(id(z))

# a="listen"
# b="silent"
# if sorted(a)==sorted(b):
#     print("anagram")
# else:
#     print("not anagrams")
    
    
    
a="this is a sentence"
result=a.split()
print(len(result))



str1 = "this is a sentence"
count =1
for i in str1:
    if i == ' ':
        count+=1
print(count)