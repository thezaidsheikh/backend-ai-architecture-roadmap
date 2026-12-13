import numpy as np

# numbers = np.array([
#     [10, 20, 30],
#     [40, 50, 60]
# ])

# print("Array:", numbers)
# print("Type:", type(numbers))
# print("Shape:", numbers.shape)
# print("Dimensions:", numbers.ndim)
# print("Data type:", numbers.dtype)
# print("Total elements:", numbers.size)


# marks = np.array([
#     [80, 90, 85],
#     [70, 75, 80],
#     [95, 90, 100]
# ])

# print("Array:", marks)
# print("Shape:", marks.shape)
# print("Dimensions:", marks.ndim)
# print("Total elements:", marks.size)
# print("Multiple elements by 2", marks * 2)
# print("Average marks:", np.mean(marks))


# print("Bonus marks", marks + 5)

# subject_bonus = np.array([5, 10, 15])

# print("Per subject bonus", marks + subject_bonus)

# Vectorization
marks_array = np.array([80, 90, 85])

# Vectorized addition
print(marks_array + 5)

# Vectorized multiplication
print(marks_array * 2)

# Vectorized comparison
print(marks_array >= 85)