
# Unit 4 - Question 4.3
# NumPy Numerical Matrix Analyzer

import numpy as np

# Generate 120 random values
arr = np.random.randint(100, 1000, 120)

# Reshape into 30 days and 4 stores
data = arr.reshape(30, 4)

print("--- 30 DAY DATA ---")
print(data)

# Weekly view
weekly = data.reshape(3, 10, 4)

print("\nWeekly Shape:", weekly.shape)

# Row-wise statistics
print("\nDaily Total:")
print(np.sum(data, axis=1))

print("\nDaily Average:")
print(np.mean(data, axis=1))

print("\nDaily Standard Deviation:")
print(np.std(data, axis=1))

# Column-wise statistics
print("\nStore Total:")
print(np.sum(data, axis=0))

print("\nStore Average:")
print(np.mean(data, axis=0))

print("\nMaximum value of each store:")
print(np.max(data, axis=0))

print("\nHighest Sales Store Index:")
print(np.argmax(np.sum(data, axis=0)))

# Extract specific week and store
print("\nFirst Week:")
print(weekly[0])

print("\nFirst Store Data:")
print(data[:, 0])

# Boolean indexing
threshold = np.percentile(data, 90)
outliers = data[data > threshold]

print("\n90th Percentile:", threshold)
print("Outliers:", outliers)

# Broadcasting: calculate percentage share
store_totals = np.sum(data, axis=0)
percentage = store_totals / np.sum(store_totals) * 100

print("\nStore Percentage Share:")
print(percentage)

# Apply 10% tax
taxed_data = data * 1.10

print("\nData after 10% tax:")
print(taxed_data)

# Replace invalid values with column medians
data_float = data.astype(float)
data_float[0, 0] = np.nan
data_float[1, 1] = np.nan

medians = np.nanmedian(data_float, axis=0)

for j in range(4):
    data_float[np.isnan(data_float[:, j]), j] = medians[j]

print("\nAfter replacing invalid values:")
print(data_float)
