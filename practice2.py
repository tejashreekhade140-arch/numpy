#Create Two-dimentional Array
import numpy as np
marks=np.array([
    [78,97,45,34],
    [89,76,15,90],
    [88,78,67,22],
    [12,23,45,67]
])
print(marks)

#Uderstand array Properties
print(marks.ndim) #ndim return diementions there are 2 dimentions column and row
print(marks.shape) # 4 roes and 4 columns 
print(marks.size) #How many elements in marks
print(marks.dtype) #it gives datatype

#Array creation function
print(np.zeros((3,3)))#3 rows and 3 columns using zero
print(np.ones((2,5))) #2 rows and 5 columns using 1
print(np.arange(1,16)) # array range from 1 to 15
print(np.linspace(0,100,5)) # from 0 to 100 this divides into 5 parts

#Indexing and slicing 
print(marks[0]) #marks of first student (first row)
print(marks[:,0]) #marks of first subject
print(marks[1,2]) #marks of second studnet,third subject
print(marks[0:2,:]) #marks of first two students

#Mathematical Operations on arrray
print(marks)
print(marks+5) # add 5 in every element of the array
print(marks*2) # every digit is multipied by 2
print(marks-10) # subtract 10 from evry element
print(marks/5) #every array element is divide by 5

#Aggregation Functions 
print(marks.sum()) #Calculate sum of all elements
print(marks.mean()) # Calculate mean (average)
print(marks.min()) #Find the min element in array
print(marks.max()) #Find the max element in array

# Axis Operations 
print(marks.mean(axis=0)) #Coumns wise mean calculation(subject wise average)
print(marks.mean(axis=1)) # row wise mean (student wise mean)