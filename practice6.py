#columns: patient 1, patient 2,patient 3
#row : three illustrative reading of heart rate
import numpy as np 
h_rate=np.array([
    [72,76,79],
    [74,85,90],
    [73,82,78]
])
#average Heart rate or each patient 
print("Average Heart Rate of Each Patient:",h_rate.mean(axis=0))

#Highest reading for each patient
print("Highest Reading for each Patient:",h_rate.max(axis=0))

#Find the reading above threshold value 80
print("Find the reading above threshold value 80:",h_rate[h_rate>80])