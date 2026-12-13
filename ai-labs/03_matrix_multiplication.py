import numpy as np 

inputs = np.array([
    [1, 2, 3],
    [4, 5, 6]
])

weights = np.array([
    [0.1, 0.2],
    [0.3, 0.4],
    [0.5, 0.6]
])

output = inputs @ weights

print("Input shape:", inputs.shape)
print("Weights shape:", weights.shape)
print("Output:")
print(output)
print("Output shape:", output.shape)