# name = "sejal"
# #indexing = 01234
# print(name[0])#s
# print(name[1])#e
# print(name[-1])#l
# #print(name[8]) Error string index out of range
# print(name[0:3])#sej
# print(name[1:])#ejal
# print(name[:3])#sej
# print(name[:])#sejal
# print(name[0:4:3])#sa
# print(name[::-1])#lajes


# s = "Python is a High level programming Language"
# print(s.lower())  #python is a high level programming language
# print(s.upper())  #PYTHON IS A HIGH LEVEL PROGRAMMING LANGUAGE
# print(s.swapcase()) #pYTHON IS A hIGH LEVEL PROGRAMMING lANGUAGE
# print(s.title())    #Python Is A High Level Programming Language
# print(s.capitalize()) #Python is a high level programming language


# print('subject marks')
# phy = 50
# chem = 60
# math =90
# print("physics ={} chemistery={} math={}".format(phy,chem,math))
# print("physics ={0} chemistery={1} math={2}".format(phy,chem,math))
# print("physics ={x} chemistery={y} math={z}".format(x=phy,y=chem,z=math))
# total=phy+chem+math
# print("total Marks",f"{total}")
# print("roll no=","7".zfill(4))

#for(initialization;condition;inc/dec)
# for i in range(5):
#     print(i)
    
# for i in range(1,5):
#     print(i)

# for i in range(1,11,2):
#     print(i)

# for i in range(1,11):
#     print(i*2)



#table
# for i in range(1,11):
#     print(i*2," ",i*3," "," ",i*4," "," ",i*5," "," ",i*6," "," ",i*7," "," ",i*8," "," ",i*9," "," ",i*10)
    
# print("--------------------------------------------------------")

# for i in range(1,11):
#     print(i*11," ",i*12 ," ",i*13 ," ",i*14 ," ",i*15," ",i*16," ",i*17," ",i*18," ",i*19," ",i*20)
    

# name ="sejal"
#        #01234
# for i in name:
#     print(i)
    
# #remove duplicate
# name ="racer"
# newname =""
# for i in name:
#     if i not in newname:
#         newname += i
# print(name)
# print(newname)



# for i in range(5,0,-1):
#      print(i)


# for i in range(10,0,-2):
#      print(i)

# name="mumbai"
# n=len(name)
# print(n)
# newname=""
# for i in range(n-1,-1,-1):
#     newname += name[i]
# print(newname)


name="racar"
print(name)
print(name[::-1])

if name == name[::-1]:
    print("pallindrome")
else:
    print("not pallindrom")