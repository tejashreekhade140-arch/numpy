#Student Performance Analysis
import numpy as np
student=np.array(["sneha","Harshit","Reva","Ketan","Swara"])
print(student)

#Create Two-dimentional Array
marks=np.array([
    [78,97,45,34],
    [89,76,15,90],
    [88,78,67,22],
    [12,23,45,67],
    [67,45,99,87]
])
print(marks)

#Calculate the Student Wise average 
# for this Use Axis Operation
# it gives row wise average
stud_avg=marks.mean(axis=1)
print(stud_avg)

#subject wise average 
# Column wise Avearage
sub_avg=marks.mean(axis=0)
print(sub_avg)

#student requiring acaddemic support
at_risk=student[stud_avg<50]
print(at_risk)

#Number of Failed students
failed=(marks<40).sum(axis=1)
print(failed)

#Hoghest marks in each subject
highest=marks.max(axis=0)
print(highest)

#student wise highest marks 
high=marks.max(axis=1)
print(high)

#identify students scoring above 75% on average
top_stud=student[stud_avg>70]
print("student Above 75% are:",top_stud)

#Find the lowest marks in each subject
low=marks.min(axis=0)
print(low)

#count students who failed in each subject
failed_count=(marks<40).sum(axis=0)
print(failed_count)

#Add 5 Grace marks without allowing any marks
updated_marks=np.clip(marks+5,0,100)
print("Original marks:",marks,"\nUpdated marks:",updated_marks)