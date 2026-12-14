# Day 02 --- NumPy Essentials and Neural Network Forward Pass

> **Purpose:** Understand the NumPy operations used to represent
> numerical data and the basic computation inside a neural-network
> neuron.\
> **Status:** NumPy exercises and a tiny forward-pass example
> completed.\
> **Repository area:** `ai-labs/`

## 1. What we covered

-   NumPy arrays (`ndarray`) and why arrays are useful for numerical
    work.
-   Array properties: `shape`, `ndim`, `size`.
-   Element-wise operations.
-   Indexing and slicing rows/columns.
-   Aggregation with `np.mean()` and the meaning of `axis`.
-   Broadcasting between a scalar and an array, and between a 2D array
    and a 1D array.
-   Vectorization: operating on arrays without writing explicit Python
    loops.
-   Element-wise multiplication (`*`) vs matrix multiplication (`@`).
-   Matrix dimensions and output shapes.
-   Introductory neural-network intuition: inputs, weights, bias,
    activation and forward pass.

## 2. Why NumPy?

Python lists are general-purpose containers. NumPy arrays are designed
for numerical computation and make operations over whole arrays concise.
NumPy's numerical operations are implemented using optimized low-level
routines, so vectorized array operations are commonly much faster than
equivalent Python-level loops for substantial numerical workloads.

``` python
import numpy as np

marks = np.array([
    [80, 90, 85],
    [70, 75, 80],
    [95, 90, 100]
])
```

Think of this as a table: 3 students × 3 subjects.

## 3. Array properties

``` python
print(marks.shape)  # (3, 3)
print(marks.ndim)   # 2
print(marks.size)   # 9
```

  Property   Meaning                       This example
  ---------- ----------------------------- --------------
  `shape`    Length along each dimension   `(3, 3)`
  `ndim`     Number of dimensions          `2`
  `size`     Total number of elements      `9`

**Mental model:** `shape` tells you the layout; `ndim` tells you how
many axes/dimensions; `size` tells you how many values exist in total.

## 4. Element-wise operations

``` python
marks * 2
marks + 5
```

NumPy applies these operations to every corresponding element.

For example:

``` text
marks + 5
[[ 85  95  90]
 [ 75  80  85]
 [100  95 105]]
```

This is element-wise arithmetic. It is not matrix multiplication.

## 5. Indexing and slicing

For a 2D array, use `[row_selector, column_selector]`.

``` python
marks[0]       # First row: [80 90 85]
marks[-1]      # Last row:  [95 90 100]
marks[:, 0]    # First column: [80 70 95]
marks[:, 1]    # Second column: [90 75 90]
marks[:, -1]   # Last column: [85 80 100]
marks[:2, :2]  # First two rows and first two columns
```

Expected result of `marks[:2, :2]`:

``` text
[[80 90]
 [70 75]]
```

**How to read `marks[:, 1]`:**

-   Before the comma: `:` means all rows.
-   After the comma: `1` means column index 1 (the second column).
-   Indexes are zero-based.

Slicing uses an exclusive stop index, just like Python lists.

## 6. Aggregation and `axis`

``` python
np.mean(marks, axis=0)
np.mean(marks, axis=1)
```

Reported outputs:

``` text
axis=0: [81.66666667 85.         88.33333333]
axis=1: [85. 75. 95.]
```

Interpretation:

  --------------------------------------------------------------------------
  Expression        What is              What remains?     Meaning here
                    reduced/collapsed?                     
  ----------------- -------------------- ----------------- -----------------
  `axis=0`          Rows                 Columns           Average per
                                                           subject

  `axis=1`          Columns              Rows              Average per
                                                           student
  --------------------------------------------------------------------------

**Mental model:** `axis=0` calculates down the rows, leaving one result
per column. `axis=1` calculates across columns, leaving one result per
row.

A reliable way to check the result shape: reducing a 2D `(3, 3)` array
along axis 0 gives a 1D result with 3 column values; reducing along axis
1 gives 3 row values.

## 7. Broadcasting

Broadcasting allows NumPy to perform operations on arrays with
compatible shapes without manually repeating/copying the smaller array.

### Scalar broadcasting

``` python
bonus_marks = marks + 5
```

The scalar `5` is applied to every element.

### 1D + 2D broadcasting

``` python
subject_bonus = np.array([5, 10, 15])
updated_marks = marks + subject_bonus
```

Shapes:

``` text
marks          -> (3, 3)
subject_bonus  -> (3,)
result         -> (3, 3)
```

The 1D array aligns with the last dimension of the 2D array, so the
three subject bonuses are applied to each row.

Result:

``` text
[[ 85 100 100]
 [ 75  85  95]
 [100 100 115]]
```

**Why it matters:** In numerical and ML code, a vector of per-feature
values (such as bias values) often needs to be applied across a batch.
Broadcasting makes that possible without explicit loops.

**Important:** Not every pair of shapes can broadcast. Compare
dimensions from right to left. Each pair must be equal, or one of them
must be `1` (missing leading dimensions behave like `1`).

## 8. Vectorization

Vectorization means expressing an operation over an entire array rather
than writing a Python loop for each element.

Loop-style Python:

``` python
values = [80, 90, 85]
updated = []

for value in values:
    updated.append(value + 5)
```

NumPy-style:

``` python
values = np.array([80, 90, 85])

print(values + 5)    # [85 95 90]
print(values * 2)    # [160 180 170]
print(values >= 85) # [False  True  True]
```

The three operations demonstrate vectorized arithmetic and comparison.

**Why it matters in AI:** Neural networks perform large numbers of
numerical operations over batches, features and weights. Vectorized
expressions let optimized numerical libraries perform this work
efficiently.

**Do not confuse:** Vectorization is the way we express the operation;
broadcasting is one mechanism NumPy uses to make compatible array shapes
work together.

## 9. Element-wise multiplication vs matrix multiplication

These are different operations.

``` python
A = np.array([
    [1, 2],
    [3, 4]
])

B = np.array([
    [5, 6],
    [7, 8]
])

print(A * B)  # Element-wise multiplication
print(A @ B)  # Matrix multiplication
```

Element-wise result:

``` text
[[ 5 12]
 [21 32]]
```

Matrix multiplication result:

``` text
[[19 22]
 [43 50]]
```

### What does matrix multiplication do?

For each output cell:

1.  Take one row from the first matrix.
2.  Take one column from the second matrix.
3.  Multiply matching positions.
4.  Add those products.
5.  That sum becomes one output cell.

Example:

``` text
A first row:  [1, 2]
B first col:  [5, 7]

(1 × 5) + (2 × 7) = 19
```

For a simple real-world analogy, imagine a student's marks and the
importance/weight assigned to each subject. Multiply each mark by its
corresponding weight and add the results to get a weighted score.

### Shape rule

If:

``` text
A has shape (m, n)
B has shape (n, p)
```

Then:

``` text
A @ B has shape (m, p)
```

The two inner dimensions must match. The outer dimensions determine the
result shape.

Example:

``` text
(2, 3) @ (3, 2) -> (2, 2)
(2, 2) @ (2, 1) -> (2, 1)
```

**Common mistake:** `A * B` is not a substitute for `A @ B`. `*`
multiplies corresponding elements; `@` combines rows and columns using
multiply-and-sum.

## 10. Neural-network intuition: why inputs, weights and bias?

Consider a toy task: estimate a student's chance of passing from two
input features:

-   Study-hours feature: `0.8`
-   Attendance feature: `0.9`

The inputs are represented as:

``` python
inputs = np.array([[0.8, 0.9]])  # Shape (1, 2)
```

A neural-network neuron has learnable weights. For this example, we
choose:

``` python
weights = np.array([
    [0.6],
    [0.4]
])  # Shape (2, 1)
```

Interpretation for this toy example:

-   The study-hours input is multiplied by `0.6`.
-   The attendance input is multiplied by `0.4`.

Weights determine how strongly each input contributes to the neuron's
weighted sum. In a real trained model, weights are learned from training
data; they are not normally chosen by hand.

### Weighted sum: inputs × weights

``` python
weighted_sum = inputs @ weights
```

Calculation:

``` text
(0.8 × 0.6) + (0.9 × 0.4)
= 0.48 + 0.36
= 0.84
```

This is the row-by-column multiply-and-add operation from matrix
multiplication.

### Bias: an additional adjustable offset

``` python
bias = -0.5
weighted_sum = inputs @ weights + bias
```

Calculation:

``` text
0.84 + (-0.5) = 0.34
```

Bias is a learnable offset added to the weighted sum. It gives a neuron
more flexibility by allowing its activation to shift independently of
the input values.

**Weights vs bias**

  -----------------------------------------------------------------------
  Weights                             Bias
  ----------------------------------- -----------------------------------
  Scale each input's contribution     Adds an offset to the weighted sum

  There is typically one weight per   A neuron typically has one bias
  input connection                    

  Learned during training             Also learned during training
  -----------------------------------------------------------------------

### Activation function: why use one?

A neuron applies an activation function to its weighted sum.

The sigmoid function is:

``` python
output = 1 / (1 + np.exp(-weighted_sum))
```

It maps a real-valued input to a value strictly between 0 and 1.

For `weighted_sum = 0.34`:

``` text
sigmoid(0.34) ≈ 0.58419052
```

An activation function such as sigmoid introduces non-linearity. Without
non-linear activations, stacking multiple linear layers would still be
equivalent to one linear transformation, limiting the patterns the
network can represent.

For this toy binary-classification illustration, a threshold of `0.5` is
used:

``` python
prediction = "Pass" if output[0, 0] >= 0.5 else "Fail"
```

This produces `Pass` in the example.

**Important caveat:** This is an educational calculation, not a trained
or validated pass/fail predictor. The inputs, weights, bias and
threshold were chosen for demonstration. A real classifier needs
representative training data, training/validation, an appropriate loss,
evaluation and a justified decision threshold. A sigmoid score is not
automatically a calibrated probability.

## 11. Complete forward-pass implementation

File: `ai-labs/04_neural_network_forward_pass.py`

``` python
import numpy as np

# 1. Input: one sample with two features
inputs = np.array([[0.8, 0.9]])

# 2. Weights: one weight for each input connection
weights = np.array([
    [0.6],
    [0.4]
])

# 3. Bias: an adjustable offset
bias = -0.5

# 4. Linear calculation: matrix multiplication + bias
weighted_sum = inputs @ weights + bias

# 5. Non-linear activation: sigmoid
output = 1 / (1 + np.exp(-weighted_sum))

# 6. Demonstration-only threshold
prediction = "Pass" if output[0, 0] >= 0.5 else "Fail"

print("Input shape:", inputs.shape)
print("Weights shape:", weights.shape)
print("Weighted sum:", weighted_sum)
print("Final output:", output)
print("Prediction:", prediction)
```

Reported output:

``` text
Input shape: (1, 2)
Weights shape: (2, 1)
Weighted sum: [[0.34]]
Final output: [[0.58419052]]
Prediction: Pass
```

### Trace the shapes

``` text
inputs:  (1, 2)
weights: (2, 1)

(1, 2) @ (2, 1) -> (1, 1)
```

The inner dimensions match (`2` and `2`). The result has one row and one
column.

## 12. Forward pass vs training

The forward pass calculates a prediction:

``` text
input -> weighted sum -> add bias -> activation -> output
```

Training adds a feedback/update loop:

1.  Initialize weights and biases.
2.  Run a forward pass to get predictions.
3.  Calculate loss by comparing predictions with target labels.
4.  Use backpropagation to calculate gradients (how parameters affect
    the loss).
5.  Use an optimizer, such as gradient descent, to update weights and
    biases.
6.  Repeat over training examples/iterations.

**Key distinction:** Forward propagation computes the output.
Backpropagation computes gradients used to update parameters. The
example in this lesson only performs a forward pass; it does not train
the model.

## 13. Common mistakes and interview traps

  -----------------------------------------------------------------------
  Question / mistake                  Correct understanding
  ----------------------------------- -----------------------------------
  Does `shape` mean number of         No. `shape` gives the size of each
  dimensions?                         dimension; `ndim` gives the number
                                      of dimensions.

  What is `size`?                     Total number of elements.

  Does `marks[:, 1]` select row 1?    No. It selects column index 1
                                      across all rows.

  Does `axis=0` mean keep row-wise    For a reduction, axis 0 is
  results?                            collapsed; one result remains per
                                      column.

  Is broadcasting the same as         No. Broadcasting handles compatible
  vectorization?                      shapes; vectorization expresses
                                      operations over whole arrays.

  Is `*` matrix multiplication?       No. `*` is element-wise; `@` is
                                      matrix multiplication.

  What must match for `A @ B`?        The number of columns in A must
                                      equal the number of rows in B.

  Why add bias?                       It gives the neuron an adjustable
                                      offset.

  Why use an activation?              To introduce non-linearity so a
                                      network can represent more complex
                                      patterns.

  Does sigmoid guarantee a correct    No. It returns a value between 0
  probability?                        and 1; calibration and model
                                      quality require evaluation.

  Did our example train a neural      No. It performed one forward pass
  network?                            with manually chosen parameters.
  -----------------------------------------------------------------------

## 14. Quick interview Q&A

**Q: What is an ndarray?**\
A: NumPy's N-dimensional array object for storing and operating on
numerical data.

**Q: `shape` vs `ndim` vs `size`?**\
A: Shape gives dimension lengths, ndim gives the number of dimensions,
and size gives the total element count.

**Q: What is broadcasting?**\
A: NumPy's rules for applying operations to arrays with compatible
shapes without explicitly repeating the smaller array.

**Q: What is vectorization?**\
A: Expressing operations over whole arrays instead of writing explicit
Python loops for each element.

**Q: `*` vs `@`?**\
A: `*` multiplies corresponding elements; `@` performs matrix
multiplication (row-by-column multiply-and-sum).

**Q: What is the matrix multiplication shape rule?**\
A: `(m, n) @ (n, p) -> (m, p)`. Inner dimensions must match.

**Q: What are weights?**\
A: Learnable parameters that scale the contribution of inputs to a
neuron.

**Q: What is bias?**\
A: A learnable offset added to the weighted sum.

**Q: Why an activation function?**\
A: It introduces non-linearity, allowing networks to model more complex
relationships than stacked linear operations alone.

**Q: What is a forward pass?**\
A: The computation that carries inputs through the network to produce
predictions.

**Q: What happens in backpropagation?**\
A: Gradients of the loss with respect to parameters are computed so an
optimizer can update them.

## 15. Day 02 exit checklist

-   [x] Create and inspect NumPy arrays.
-   [x] Explain `shape`, `ndim` and `size`.
-   [x] Select rows and columns using indexing/slicing.
-   [x] Explain `axis=0` and `axis=1` for means.
-   [x] Perform scalar and vector broadcasting.
-   [x] Perform vectorized arithmetic and comparison.
-   [x] Distinguish element-wise multiplication from matrix
    multiplication.
-   [x] Explain matrix multiplication with row × column.
-   [x] Check matrix multiplication shapes.
-   [x] Implement a tiny forward pass with weights, bias and sigmoid.
-   [x] Explain that the example is not a trained model.

## 16. One-minute revision

-   **Array:** numerical N-dimensional structure.
-   **Shape:** dimensions; **ndim:** number of dimensions; **size:**
    total elements.
-   **Indexing:** select an element/row/column; **slicing:** select a
    range.
-   **Axis 0:** reduce rows, keep column results; **axis 1:** reduce
    columns, keep row results.
-   **Broadcasting:** compatible shapes work together without manual
    repetition.
-   **Vectorization:** array-wide operations instead of explicit Python
    loops.
-   **`*`:** element-wise multiplication; **`@`:** matrix
    multiplication.
-   **Matrix shape:** `(m, n) @ (n, p) -> (m, p)`.
-   **Weights:** scale input contributions; **bias:** adds an offset.
-   **Activation:** introduces non-linearity.
-   **Forward pass:** input → weighted sum → bias → activation → output.
-   **Training:** forward pass + loss + backpropagation + optimizer
    updates.

## 17. Roadmap boundary / next work

The 12-week roadmap limits NumPy to a few focused sessions and asks for
an intuitive understanding of arrays, shapes, indexing, broadcasting,
vectorization and matrix multiplication---not advanced NumPy internals
or lengthy linear-algebra proofs.

The next planned system-design exercise in the first-week sequence is a
URL shortener: clarify requirements, define APIs and data model, draw
read/write paths, and discuss caching, key generation, storage and
analytics. The broader ML-foundations topics (loss, gradient descent,
training/validation/test splits and backpropagation) are subsequent
learning topics; this lesson only introduced the forward-pass intuition.
