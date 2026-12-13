import numpy as np

marks = np.array([
    [80, 90, 85],
    [70, 75, 80],
    [95, 90, 100]
])

print(marks[0])      # First row - [80 90 85]
print(marks[:, 0])   # First column - [80 70 95]
print(marks[-1])   # Last Row - [ 95  90 100]
print(marks[:, 1])   # Second column - [90 75 90] 
print(marks[:,-1]) # Marks of all student sin the third subject - [ 85  80 100]
print(marks[:2, :2]) # First 2 strudents and first 2 subject
print(np.mean(marks, axis=0))
print(np.mean(marks, axis=1))