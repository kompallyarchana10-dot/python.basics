# #file handling
# #open
# file=open("students.txt","r")
# print(file.read())
# file.close()
# #write
# file=open("students.txt","w")
# file.write("Hi ananya\n")
# file.write("hi anurag\n")
# file.close()
# #append
# file=open("students.txt","a")
# file.write("hi archana\n")
# file.write("hi archana\n")
# print("data is changed")
# file.close()
# #writelines
# file=open("students.txt","w")
# file.write("Hi ananya\n")
# line=["nandhan\n","anurag\n","CR\n","GR\n","archana\n"]
# file.writelines(line)
# print("data is changed")
# file.close()
# #readlines
# file=open("students.txt","r")
# print(file.readline())
# print(file.readline())
# print(file.readline())
# print("data is changed")
# file.close()
# #readlines
# file=open("students.txt","r")
# print(file.readlines())
# print("data is changed")
# file.close()
# file=open("students.txt","r")
# for i in file:
#     print(i)
# file.close()
# print("data is changed")
# file.close()
# with open("students.txt","r") as file1:
#     for line in file1:
#         print(line)
#     print("data is changed")
