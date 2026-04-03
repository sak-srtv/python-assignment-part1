# Part 1: PYTHON BASICS AND CONTROL FLOW

# ==========================================
# TASK 1- DATA PARSING AND PROFILE CLEANING
# ==========================================

raw_students = [
    {"name": "  ayesha SHARMA  ", "roll": "101", "marks_str": "88, 72, 95, 60, 78"},
    {"name": "ROHIT verma",       "roll": "102", "marks_str": "55, 68, 49, 72, 61"},
    {"name": "  Priya Nair  ",    "roll": "103", "marks_str": "91, 85, 88, 94, 79"},
    {"name": "karan MEHTA",       "roll": "104", "marks_str": "40, 55, 38, 62, 50"},
    {"name": " Sneha pillai ",    "roll": "105", "marks_str": "75, 80, 70, 68, 85"},
]

new_students = []

for student in raw_students:

    # Name with leading/trailing whitespace removed and converted to Title Case
    name = student["name"].title().strip()
        
    # roll converted from a string to an integer.
    roll= int(student["roll"])
   
    # marks_str is converted into an integer and split on ", "
    marks = [int(m) for m  in student["marks_str"].split(", ")]
        
    # Verify that name is valid
    word = name.replace(" ", "")
    if word.isalpha():
        print(name + " ✓ Valid name")
    else:
        print(name + " ✗ Invalid name")

    # Print formatted profile card
    print("=============================")
    print(f"Student : {name}")
    print(f"Roll No : {roll}")
    print(f"Marks : {marks}")
    print("=============================")

    new_students.append({
        "name": name,
        "roll": roll,
        "marks": marks
        })
   
# print the name in ALL CAPS and lowercase for the student with roll number 103
for student in new_students:
    if student["roll"]==103:
        name =student["name"]
        print("\nRoll 103 Name Format : ")
        print("Uppercase :", name.upper())
        print("Lowercase : ", name.lower())


# ===================================================
# TASK 2- MARKS ANALYSIS USING LOOPS AND CONDITIONALS
# ===================================================


student_name = "Ayesha Sharma"
subjects     = ["Math", "Physics", "CS", "English", "Chemistry"]
marks        = [88, 72, 95, 60, 78]

# print each subject alongside its marks and a grade label based on this scheme
for i in range(len(subjects)):
        
    if 90<=marks[i]<=100:
        grade = "A+"
    elif 80<=marks[i]<=89:
        grade = "A"
    elif 70<=marks[i]<=79:
        grade = "B"
    elif 60<=marks[i]<=69:
        grade = "C"
    else:
        grade = "F"
    print(subjects[i], marks[i], grade)


# Total marks (sum of all subjects)
print("Total marks : ", sum(marks))

# Average marks (rounded to 2 decimal places)   
avg_marks = sum(marks)/len(marks)
print(f"Average Marks : {avg_marks:.2f}")

# Highest scoring subject (name + marks)
max_marks= max(marks)
j=marks.index(max_marks)
print("Highest scoring subject : ", subjects[j], max_marks)

# Lowest scoring subject (name + marks)    
min_marks= min(marks)
k=marks.index(min_marks)
print("Lowest scoring subject : ", subjects[k], min_marks)

# marks entry system
new_subjects_added=0
while True:
    subject = input("Enter subject name : ")
    if subject.lower()=="done":
        break
    
    marks_val = input("Enter marks : ")

    try:
        mark=float(marks_val)

        if 0<=mark<=100:
            subjects.append(subject)
            print(subjects)
            marks.append(mark)
            print(marks)
            new_subjects_added = new_subjects_added+1
        else:
            print("Marks should be between 0 and 100")

    except ValueError:
        print("do not crash, and do not add invalid entries to the list.")

# Updated Average 
total = sum(marks)
avg = total/len(marks)
        
print(f"New subjects added : {new_subjects_added}")
print(f"New avg marks : {avg:.2f}")


# ===================================
# TASK 3- CLASS PERFORMANCE SUMMARY
# ===================================

class_data = [
    ("Ayesha Sharma",  [88, 72, 95, 60, 78]),
    ("Rohit Verma",    [55, 68, 49, 72, 61]),
    ("Priya Nair",     [91, 85, 88, 94, 79]),
    ("Karan Mehta",    [40, 55, 38, 62, 50]),
    ("Sneha Pillai",   [75, 80, 70, 68, 85]),
]

print(f"{'Name':<18} | {'Average'} | Status")
print("-"*40)

pass_count = 0
fail_count = 0
topper_avg_marks=0
averages=[]


# Looping through class data for each student

for i in range(len(class_data)):
    name=class_data[i][0]
    marks=class_data[i][1]

# Computing average (rounded to 2 decimal places)

    total_marks=sum(marks)
    avg_marks = sum(marks)/len(marks)
    averages.append(avg_marks)

# Assigning a result status: Pass if average ≥ 60, else Fail
  
    if avg_marks>=60:
        result_status = "Pass"
        pass_count += 1
    else:
        result_status = "Fail"
        fail_count += 1

    if avg_marks>topper_avg_marks:
        topper_avg_marks=avg_marks
        topper_name=name


# Printing a formatted class report

    print(f"{name:<18} | {avg_marks:7.2f} | {result_status}")


# Number of students who passed and who failed

print("Number of students who passed :", pass_count)
print("Number of students who passed :", fail_count)
      
# Class topper (name + average)

print(f"Class Topper : {topper_name} ({topper_avg_marks:.2f})")

# Class average (average of all five students' averages)

class_avg=sum(averages)/len(averages)

print(f"Class Average : {class_avg:.2f}")

# ===================================
# TASK 3- STRING MANIPULATION UTILITY
# ===================================
   
essay = "  python is a versatile language. it supports object oriented, functional, and procedural programming. python is widely used in data science and machine learning.  "


clean_essay = essay.strip()
print("Clean Essay - ")
print(clean_essay)

title_case=clean_essay.title()
print("Title Case - ")
print(title_case)

python_count=clean_essay.count("python")
print("Python Count - ")
print(python_count)

replace_python=clean_essay.replace("python","Python 🐍")
print("Replace python with Python 🐍 - ")
print(replace_python)

split_essay=clean_essay.split(".")
print("Split clean_essay to sentences - ")
print(split_essay)


for i, sentence in enumerate(split_essay, 1):
    sentence=sentence.strip()
    if sentence=="":
        continue
    if not sentence.endswith("."):
        sentence=sentence+"."
    print(f"{i}. {sentence}")


    

 

       
   
    
           

