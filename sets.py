set={1,1,2,3,4,5,5,5,6}
print(set)
s1={1,2,3,4}
s2={4,3,2,1}
print(s1)
print(s2)
s1={34,47,56,20,39,12}
a={12,39,20,56,47,34}
print(s1)
print(a)
#s={1,2,3,4}
#print(s[2])
#duplicate values
a={12,12,13,14,15,15,15,15,15,16,17,17,17,17}
print(a)
#empyt set
#a={} 
# e=set()    #dict
##print(e)
#Accessing the element
s1={"monica","simon","Dayal","Kali","deva"}
for i in s1:
    print(i)
#adding the elements
A={12,34,35,68,90,13,7}
A.add(11)
print(A)
#update
a={10,25,30,40,45,50,55}
a.update([20,15]) 
print(a)
#deleting the elements:
A={13,14,14,15,16,16}
A.remove(14)
print(A)    
#discard
A={13,14,14,15,16,16}
A.discard(15)
print(A)
A={14,15,16,16}
A.discard(12)
print(A)
#clear
a={1,2,3,4,5}
a.clear()
print(a)
a={1,2,6,7,4,5}
a.pop()
print(a)
# #mathematical operators
#union 
A={1,2,3,4}
B={3,4,5,6}
print(A|B)
#intersection
A={1,2,3,4}
B={3,4,5,6}
print(A&B)
#difference
A={1,2,3,4}
B={3,4,5,6}
print(A-B)
print(B-A)
#symmetric differnce
A={1,2,3,4}
B={3,4,5,6}
print(A^B)
print(B^A)
A={1,2,3,4}
B={3,4,5,6}
print(A.union(B))
print(A.intersection(B))
print(A.difference(B))
print(A.symmetric_difference(B))
#length
s={10,15,20,25,30}
print(len(s))
#max
s={12,14,16,18,20}
print(max(s))
#min
s={13,16,18,22,24}
print(min(s))
#sum
s={10,20,30,40,50}
print(sum(s))
#sort
s={12,23,35,45,46}
#s.sort()
#print(s)
#s={12,23,35,45,46}
#s.reverse()
#print(s)
#count
#s={12,23,35,45,46}
#s.count()
#print(s)





