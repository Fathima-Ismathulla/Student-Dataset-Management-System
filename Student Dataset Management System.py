
# ==================================================
# STUDENT DATASET MANAGEMENT SYSTEM
# ==================================================

# Step 1: Import NumPy
import numpy as np


# Step 2: Create Student Dataset
students = np.array([
    [1001, 18, 85, 78, 90, 88],
    [1002, 19, 75, 82, 80, 85],
    [1003, 18, 90, 88, 85, 92],
    [1004, 20, 65, 70, 75, 72],
    [1005, 19, 88, 92, 89, 95],
    [1006, 18, 72, 75, 78, 80],
    [1007, 21, 95, 90, 92, 96],
    [1008, 19, 80, 85, 82, 84],
    [1009, 20, 68, 72, 70, 75],
    [1010, 18, 92, 95, 90, 98],
    [1011, 19, 78, 80, 85, 82],
    [1012, 20, 85, 88, 86, 90],
    [1013, 18, 70, 68, 75, 72],
    [1014, 21, 96, 94, 92, 97],
    [1015, 19, 82, 84, 80, 86],
    [1016, 20, 74, 78, 76, 79],
    [1017, 18, 89, 91, 88, 93],
    [1018, 19, 67, 70, 72, 74],
    [1019, 20, 91, 89, 95, 94],
    [1020, 18, 84, 86, 82, 88]
])


# Step 3: Display Student Dataset
headers = ["Student ID", "Age", "Math",
           "Science", "English", "AI"]

def display_table(title, data):

    print("\n" + "=" * 75)
    print(title.center(75))
    print("=" * 75)

    print("{:<12} {:<6} {:<8} {:<10} {:<10} {:<6}".format(*headers))
    print("-" * 75)

    for student in data:
        print("{:<12} {:<6} {:<8} {:<10} {:<10} {:<6}".format(
            *student
        ))

    print("=" * 75)


display_table("COMPLETE STUDENT DATASET", students)


# Step 4: Display Array Properties
print("\n======== ARRAY PROPERTIES ========")

print("Shape      :", students.shape)
print("Dimensions :", students.ndim)
print("Size       :", students.size)
print("Data Type  :", students.dtype)


# Step 5: Display Individual Subject Marks
print("\n=============================== STUDENT MARKS ===============================")

math_marks = students[:, 2]
science_marks = students[:, 3]
english_marks = students[:, 4]
ai_marks = students[:, 5]

print("Math Marks    :", math_marks)
print("Science Marks :", science_marks)
print("English Marks :", english_marks)
print("AI Marks      :", ai_marks)


# Step 6: Calculate Subject Averages
print("\n========= SUBJECT AVERAGES =========")

print("Math Average    :", np.mean(math_marks))
print("Science Average :", np.mean(science_marks))
print("English Average :", np.mean(english_marks))
print("AI Average      :", np.mean(ai_marks))


# Step 7: Find Highest and Lowest AI Marks
print("\n========== AI PERFORMANCE ==========")

print("Highest AI Mark :", np.max(ai_marks))
print("Lowest AI Mark  :", np.min(ai_marks))

highest_student = students[np.argmax(ai_marks)]
lowest_student = students[np.argmin(ai_marks)]

print("Highest Scoring Student ID:", highest_student[0])
print("Lowest Scoring Student ID :", lowest_student[0])


# Step 8: Python Lists vs NumPy Arrays
print("\n=====================================")
print("       PYTHON LISTS VS NUMPY ARRAYS")
print("=====================================")

# Python List
python_marks = [85, 78, 90, 88]

print("\nPYTHON LIST")
print("Original List :", python_marks)

python_marks.append(95)

print("After Append  :", python_marks)

# NumPy Array
numpy_marks = np.array([85, 78, 90, 88])

print("\nNUMPY ARRAY")
print("Original Array:", numpy_marks)

updated_marks = numpy_marks + 5

print("After Adding 5:", updated_marks)


# Step 9: Convert 2D Array into 3D Array
classrooms = students.reshape(2, 10, 6)

print("\n=========== 3D ARRAY ============")
print(classrooms)


# Step 10: Display 3D Array Properties
print("\n======== 3D ARRAY PROPERTIES ======")

print("Shape      :", classrooms.shape)
print("Dimensions :", classrooms.ndim)
print("Size       :", classrooms.size)


# Step 11: Display Classroom 1
display_table("CLASSROOM 1", classrooms[0])


# Step 12: Display Classroom 2
display_table("CLASSROOM 2", classrooms[1])


# ==================================================
# END OF STUDENT DATASET MANAGEMENT SYSTEM
# ==================================================
