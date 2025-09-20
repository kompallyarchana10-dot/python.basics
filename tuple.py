#T=(10,20,30)
#print(T)
#print(type(T))
#creating a tuple:
#Empty tuple
#A=()
#tuple with single value
#s=(12,)
#a=12
##print(type(s))
#print(type(a))
#print(type(b))
#Accessing an element from tuple
#A=(10,20,30,40,50)
#print(A[0])
#print(A[1])
#print(A[2])
#print(A[3])
##print(A[-1])
##print(A[-3])
#print(A[-4])
#print(A[-5])
##slicing the tuple
A=(10,20,30,40,50)
print(A[1:5])
print(A[2:3])
print(A[:3])
print(A[0:5])
#changing the values
#a=(10,20,30,40,50)
#a[2]=60
#print(a)#'tuple' object does not support item assignment
#mathematical operation 
#concatination
a=(1,2)
b=(3,4)
c=a+b
print(c)
#repetition
a=(4,5)
n=a*4
print(n)
#membership operator
a=("apple","cherry","banana")
print("apple"in a)
print("mango" in a)
#index
s=(5,10,20,25,5,5,30,35)
print(s.index(20))
#count
s=(5,10,20,20,20,25,30,35)
print(s.count(20))
#length
s=(1,2,3,4,5,6)
print(len(s))
#max
s=(1,2,3,4,5,6,8,10)
print(max(s))
#min
s=(1,2,3,4,5,6,8,10)
print(min(s))
#sum
s=(1,2,3,4,5,6,8,10)
print(sum(s))         
# nested tuple 
N=(1,2,(3,4),(5,7),(8,9))
print(N[4])
print(N[3][0])
#iterating the tuple using for loop
a=("archana","sana","navya","amrutha","prasanna") 
for i in range(1,4):
    print(a[i])
#sum of all elements in yhe tuple
s=(2,4,6,8,10,12)
sum=0
for i in s:
    sum=sum+i
print(sum)
# find the length of tuple without using len
a=(10,20,30,40,50)
count=0
for i in a:
    count+=1
print("length of tuple:",count)
#multiply each element with 2 in the list
a=(2,4,6,8,10)
m=[]
for i in a:#list
    m.append(i*2)
print(m)








