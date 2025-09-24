import array

# Sample student marks
marks = [78, 85, 92, 67, 88]

# ----- Integers -----
total = sum(marks)
average = total / len(marks)
minimum = min(marks)
maximum = max(marks)

# ----- Strings (Formatted Output) -----
print(f"Total Marks: {total}")
print(f"Average Marks: {average:.2f}")
print(f"Minimum Mark: {minimum}")
print(f"Maximum Mark: {maximum}")

# ----- Booleans -----
threshold = 75
if average > threshold and maximum > 90:
    print("Performance: Above Standard")
else:
    print("Performance: Below Standard")
        
# ----- Lists -----
students = ['Alice', 'Bob', 'Charlie']
print("Original student list:", students)

#= Add a student
students.append('Diana')

# Remove a student (e.g., remove Bob)
students.remove('Bob')

# Display before and after sorting
print("List before sort:", students)
students.sort()
print("List after sort:", students)

# ----- Arrays -----
marks_array = array.array('i', marks)
array_sum = sum(marks_array)
print(f"Sum of marks from array: {array_sum}")

# ----- Dictionaries -----
records = [
    {'id': 1, 'name': 'Alice', 'value': 78},
    {'id': 2, 'name': 'Bob', 'value': 85},
    {'id': 3, 'name': 'Charlie', 'value': 92},
]

# Update Bob's mark
for record in records:
    if record['name'] == 'Bob':
        record['value'] = 88

# Delete Charlie's record
records = [r for r in records if r['name'] != 'Charlie']
