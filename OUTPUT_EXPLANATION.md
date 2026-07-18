# Output Explanation

This note explains the training output you saw when running the project.

## Why these lines appear

The messages are printed because `SplitData.py` runs training code when it is imported. Django imports that module during startup, so the model training and evaluation logs appear in the terminal.

## What each line means

### `data (5187, 16)`
- The full dataset has **5187 rows** and **16 feature columns**.
- Each row is one URL sample.
- The 16 columns are the phishing-related features used by the model.

### `train (4149, 16)`
- After splitting the data, the training set contains **4149 rows**.
- The model learns from these rows.

### `test (1038, 16)`
- The test set contains **1038 rows**.
- These rows are held back for evaluation.

### `NUmber of features= 5` repeated many times
- This comes from `DecisionTree.fit()`.
- Each decision tree is trained using **5 randomly selected features** at each split.
- It prints once for every tree/fit operation, so it repeats many times in a Random Forest.
- The spelling in the print statement is just a typo in the code.

### `0.7973005543504459`
- This is the model accuracy from the training/evaluation code.
- In this project, it is calculated on the **training set**, not the test set.
- That means about **79.73%** of the training labels were predicted correctly.

### Confusion matrix
```text
[[1307  684]
 [ 157 2001]]
```

This matrix is read as:
- Row 1 = actual class 0
- Row 2 = actual class 1
- Column 1 = predicted class 0
- Column 2 = predicted class 1

So:
- **1307** legitimate URLs were correctly classified as legitimate.
- **684** legitimate URLs were incorrectly classified as phishing.
- **157** phishing URLs were incorrectly classified as legitimate.
- **2001** phishing URLs were correctly classified as phishing.

### `Recall: 0.9272474513438369`
- Recall measures how many actual phishing URLs were correctly found.
- Formula:

$$
\text{Recall} = \frac{TP}{TP + FN}
$$

- Here:
  - `TP = 2001`
  - `FN = 157`
- So recall is about **92.72%**.

## Simple interpretation

- The model is catching most phishing URLs.
- It still misses some phishing URLs and also flags some safe URLs as phishing.
- The training output shows the model is working, but the accuracy is measured on the training data, so it does not fully represent real-world performance.

## Important note

If you want cleaner startup output, the training code should be moved out of module import time in `SplitData.py`.
That would stop Django from printing training logs every time the project starts.

## Plain meaning of the numbers

- `0` usually means **legitimate / safe**
- `1` usually means **phishing / suspicious**

