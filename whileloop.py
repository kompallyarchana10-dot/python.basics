#while condition
#code of block
i=1
while i>5:
    print(i)
    i+=1
# 10 to 1
i=10
while i>0:
    print(i)
    i-=1
# print the squares of numbers from 2 to 6
i=2
while i<7:
    print(i*i)
    i+=1
#print the squares of 1
i=1
while i<=10:
    print(1*i)
    i+=1
#print the squares of 12
i=1
while i<11:
    print(12*i)
    i+=1
# even numbers from 0 to 20 
i=0
while i<=20:
    print(i)
    i+=2
#odd numbers from 1 to 35
i=1
while i<=35:
    print(i)
    i+=2
#print sum of 25 numbers
i=1
total=0
while i<=25:
    total=total+i
    print(total)
    i+=1
# print 5!
i=1
total=1
while i<=5:
    total=total*i
    print(total)
    i+=1             
# break, continue, pass
i=1
for i in range(1,11):
    if i%2!=0:
        pass
    else:
        print(i)
for i in range(1,6):
    if i==3:
        continue
    print(i)
for i in range(1,11):
    if i==5:
        break
    print(i)
i=1
while i<=10:
    if i==5:
        break
    print(i)
    i=i+1

    
         