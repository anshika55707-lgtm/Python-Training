# Python Training - Day 1: List and Array Practice

# Q1. Find the intersection of two lists (without duplicates).
a = [1, 2, 2, 1]
b = [2, 2]
intersection = []

for item in b:
    if item in a and item not in intersection:
        intersection.append(item)

print("Q1 - Intersection:", intersection)

# Q2. Move all zeros to the end while keeping the order of other values.
values = [0, 1, 0, 3, 12]
non_zero_values = []
zero_count = 0

for item in values:
    if item == 0:
        zero_count += 1
    else:
        non_zero_values.append(item)

values = non_zero_values + [0] * zero_count
print("Q2 - Zeros moved to the end:", values)

# Q3. Find the value common to all three lists.
a = [1, 2, 3]
b = [2, 3, 4]
c = [3, 4, 5]

for item in a:
    if item in b and item in c:
        print("Q3 - Common value:", item)

# Q4. Find the maximum number of consecutive 1s.
values = [1, 1, 0, 1, 1, 1, 0, 1, 1, 1, 1]
count = 0
max_count = 0

for item in values:
    if item == 1:
        count += 1
        max_count = max(max_count, count)
    else:
        count = 0

print("Q4 - Maximum consecutive 1s:", max_count)

# Q5. Product of array elements except the current element.
values = [1, 2, 3, 4]
result = []

for i in range(len(values)):
    product = 1
    for j in range(len(values)):
        if i != j:
            product *= values[j]
    result.append(product)

print("Q5 - Product except self:", result)

# Q6. Rotate a list to the right by k positions.
arr = [1, 2, 3, 4, 5]
k = 2

k = k % len(arr)
arr = arr[-k:] + arr[:-k]
print("Q6 - Rotated list:", arr)

# Q7. Replace the first two elements with six new elements.
a = [1, 2, 3, 4, 5, 6, 7, 8, 9]
a[:2] = [10, 20, 30, 40, 50, 60]
print("Q7 - Slice assignment:", a)
