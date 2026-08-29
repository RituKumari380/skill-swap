# list1=[1,2,3,4]
# print(list1)
# print(list1[2])
# list1[3]=99
# print(list1)
# #traverse in list
# for i in list1:
# print(list1)
#find the everge of presrnt list
# list2=[11,22,33,3]
# add=(list2[0]+list2[1]+list2[2])/3
# print(add)

# print(len(list2))
# list2.sort()
# print(list2)
# pop=list2.pop()
# print(pop)
# # push=list2.push(999)
# # print(push)
# print(list2.remove(22))
# print(list2)
# list2.insert(9889)
# print(list2)
# list2.reverse()
# print(list2)
# tuple
# t1=(1,2,3,4,5)
# print(t1)
# print(type(t1))

# #set
# s1={2,455,4,6,758,}
# print(s1)
# print(type(s1))

# #dict
# d={
#     "name" : "ritu",
#     "city":"lucknow",
#     "name":"kuhcdw"
#     }
# print(d)
# print(d["name"])
# d.pop("name")
# d.push("sc")
# for i in d:
#     print(i)
# methods or function in python

# def methodName():
#     print("this is new method")
# methodName()
#non parmeterized method
# def myName(name):
#     print(name)
# myName("Raghav")
#create a method to check number is even or odd
# def even_Odd(num):
#     if num%2==0:
#         print("even")
#     else:
#         print("odd")
# even_Odd(21)
# #create a function to check number
# #wap to find the factorial of a number
# #wap to find the sum of first n nutural number
# #function to perform airthmetic opertions
# class ClassName:
#     def display(self):
#         print("hello display method")
# obj = ClassName()
# obj.display()

# class ClassName:
#     def_init_(self):
#        print("this is constructor")
# obj = ClassName()
# class Student:
#     def display(self,name,city):
#         print("display from student")
#         print(name)
#         print(city)
# s=Student()
# s.display("ritu","lucknow")

# class Student:
#     def _init_(self,id,name):
#         self.id=id
#         self.name=name
#     def showDetails(self):
#         print(self.id)
#         print(self.name)
# s=Student(101, "ritu")
# s.showDetails()
# # inhertanc e
# class Animal:
#     def show(self):
#         print("animal show method")
# class Cat(Animal):
#     def makeSound(self):
#         print("mewwoo")
# c= Cat()
# c.makeSound()
# class Dadaji:
#     def show(self):
#         print("show from Dadaji")
# class Papaji(Dadaji):
#     def output(self):
#         print("outputfrom papaji class")
# class Betaji(Papaji):
#     def display(self):
#         print("display from betaji")

#  pandas 
import pandas as pd
# data={
#     "name":["shivam","suraj","aditya"]
#     "city":["lucknow","sitapur","kanpur"]
#     "course":["it","cse","aiml"]

# }
# df=pd.DataFrame(data)
# # print(df)
# # print(df.info())
# # print(df.describe())
# df.to_csv("tech4b.csv")
# studentdetails=pd.read_csv("tech4b.csv")
# print(studentdetails)
# print(df)
# print(df.head())
# print(df.tail())
# print(df.info())
# print(df.describe())

import matplotlib.pyplot as plt
import numpy as np
x=np.array([2,7])
y=np.array([2,4])
x1=np.array([0,2,9,5])
y1=np.array([0,1,7,6])
plt.plot(x,y,x1,y1)
plt.show()