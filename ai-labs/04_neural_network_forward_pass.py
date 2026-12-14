
import numpy as np

# 1. Student input data
inputs = np.array([
    [0.8, 0.9]
])

# 2. Weights (importance of each feature)
weights = np.array([
    [0.6],
    [0.4]
])

# 3. Bias
bias = -0.5

# 4. Matrix multiplication + bias
weighted_sum = inputs @ weights + bias

# 5. Sigmoid activation
output = 1 / (1 + np.exp(-weighted_sum))

print("Input shape:", inputs.shape)
print("Weights shape:", weights.shape)
print("Weighted sum:", weighted_sum)
print("Final output:", output)

# 6. Classification using threshold
prediction = "Pass" if output[0, 0] >= 0.5 else "Fail"

print("Prediction:", prediction)
