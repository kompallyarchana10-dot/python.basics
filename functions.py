# def greet():
#     print("hello world")
# greet()
# def greet(name):
#     print("hello", name)
# greet("archana")
# #positinal arguements
# def greet(name,branch):
#     print("hello",name,"your branch is",branch)
# greet("archana","CSC")
# #keywords arguements
# def greet(branch,name):
#     print("hello",name,"your branch is",branch)
# greet(name="archana",branch="CSC")
# #default arguments
# def greet(branch,name="student"):
#     print("hello",name,"your branch is",branch)
# greet(name="archana",branch="CSC")
# #variable length argument
# #*args
# L=[10,20,30,40,50]
# def summ(*L):
#     print(sum(L))
# summ(10,20,30,40,50)
# #**
# def data(**info):
#     for key,value in info.items():
#         print(key,":",value)
# data(name="archana",branch="CSC",rollno="34")
# data(name="nandhan",branch="CSC",rollno="36")
# data(name="nikhil",branch="CSC",rollno="16")
# data(name="kaveri",branch="CSC",rollno="15")
# data(name="ananya",branch="CSC",rollno="35")
# #scope of the variable:
# #1.local variable 2.global function
# x=10
# print("x=10" is "global")
# print("y=5" is "local")
# def test():
#     y=5
#     print("inside function:",x,y)
# test()
# print("outside function:",x)
# #normal function
# def sqe(x):
#     print(x**2)
# sqe(5)
# #lambdaf unction for squarin a number
# squ=lambda x:x*x
# print(squ(20))
# #recursive function
# #normal factorial function:
# def factorial(n):
#     fact=1
#     for i in range(n,0,-1):
#         fact=fact*i
#     print(fact)
# factorial(7)
# factorial(5)
# #recursive function
# def Rfactorial(n):
#     if n==0:
#         return 1
#     else:
#         return n * Rfactorial(n-1)
# print(Rfactorial(5))
# #higher order functions:
# #Map
# numbers=[1,2,3,4,5]
# squ=list(map(lambda x:x*x,numbers))
# print(squ)
# #filter:
# numbers=[1,2,3,4,5]
# squ=list(filter(lambda x:x%2==0,numbers))
# print(squ)
# #reduce:
# from functools import reduce
# numbers=[1,2,3,4,5]
# squ=reduce(lambda x,y:x+y,numbers)
# print(squ)
# #write a function  to check wheather the number is even or odd
# def check(n):
#     if n%2==0:
#         print("even")
#     else:
#         print("odd")
# check(2)
# check(5)
# check(0)
# def check(n):
#     if n>0:
#         print("positive")
#     elif n==0:
#         print("zero")
#     else:
#         print("negative")
# check(3)
# check(0)
# check(-12)
# [a,b,c]=[4,9,13]
# if a>b and a>c:
#     print("a is greater")
# elif b>c and b>a:
#     print("b is greater")
# else:
#     print("c is greater")
             