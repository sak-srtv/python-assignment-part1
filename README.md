# Assignment 3 - Python Basics and Control Flow

A comprehensive Python assignment demonstrating fundamental programming concepts including data parsing, control flow, list operations, and string manipulation.

## 📋 Project Overview

This assignment contains four Python tasks that cover essential Python concepts for working with student data and educational applications.

## 📁 Files

### 1. **part1_grade_tracker.py**
**Data Parsing and Profile Cleaning**

Processes raw student data with inconsistent formatting and cleans it into a structured format.

**Features:**
- Removes leading/trailing whitespace from names
- Converts names to Title Case for consistency
- Converts roll numbers from strings to integers
- Parses comma-separated marks strings into integer lists
- Validates names (alphabetic characters only)
- Generates formatted student profile cards
- Outputs student names in ALL CAPS and lowercase

**Example Output:**
```
Ayesha Sharma ✓ Valid name
=============================
Student : Ayesha Sharma
Roll No : 101
Marks : [88, 72, 95, 60, 78]
=============================
```

---

### 2. **task2.py**
**Student Grade Analysis and Mark Entry System**

Analyzes a student's performance across multiple subjects and provides an interactive mark entry system.

**Features:**
- Displays subject-wise marks with letter grades (A+, A, B, C, F)
- Calculates total marks across all subjects
- Computes average marks (rounded to 2 decimal places)
- Identifies highest and lowest scoring subjects
- Interactive input system for adding new subjects and marks
- Validates mark entries (0-100 range)
- Handles invalid input gracefully

**Grading Scheme:**
- A+: 90-100
- A: 80-89
- B: 70-79
- C: 60-69
- F: Below 60

---

### 3. **task3.py**
**Class Report Generation**

Generates a comprehensive report for an entire class showing average performance and pass/fail status.

**Features:**
- Iterates through multiple students in a class
- Calculates individual averages for each student
- Assigns pass/fail status (Pass ≥ 60 average, Fail < 60)
- Counts total number of passed and failed students
- Identifies the topper (student with highest average)
- Generates a formatted class report table
- Displays statistics summary

**Example Output:**
```
Name               | Average | Status
----------------------------------------
Ayesha Sharma      |   78.60 | Pass
Rohit Verma        |   61.00 | Pass
Priya Nair         |   87.40 | Pass
Karan Mehta        |   49.00 | Fail
Sneha Pillai       |   75.60 | Pass
```

---

### 4. **task4.py**
**Text Processing and String Manipulation**

Performs various string operations on an essay about Python programming.

**Features:**
- Strips leading/trailing whitespace
- Converts text to Title Case
- Counts specific word occurrences (case-insensitive)
- Replaces words with formatted alternatives
- Splits text into sentences
- Formats sentences with numbering
- Handles empty strings gracefully
- Ensures sentences end with periods

**Operations:**
1. Clean essay (remove extra whitespace)
2. Convert to Title Case
3. Count occurrences of "python"
4. Replace "python" with "Python 🐍"
5. Split into sentences
6. Format as numbered list

---

## 🚀 How to Run

### Run individual scripts:
```bash
python part1_grade_tracker.py
python task2.py
python task3.py
python task4.py
```

### For task2.py (Interactive Mode):
```bash
python task2.py
# Follow prompts to enter subject names and marks
# Type "done" when finished entering new subjects
```

## 📚 Concepts Covered

- **Data Types**: Lists, Dictionaries, Tuples, Strings
- **Control Flow**: For loops, While loops, If-elif-else statements
- **String Methods**: `strip()`, `title()`, `split()`, `replace()`, `count()`
- **List Operations**: Indexing, `sum()`, `max()`, `min()`, `enumerate()`
- **Input Validation**: Type checking and range validation
- **Exception Handling**: Try-except blocks for user input
- **String Formatting**: F-strings and format specifications

## 💡 Key Learning Points

1. **Data Cleaning**: Working with messy real-world data
2. **Algorithm Design**: Implementing grading systems and statistical calculations
3. **User Interaction**: Creating interactive programs with input validation
4. **String Processing**: Advanced text manipulation techniques
5. **Code Organization**: Structuring code for readability and maintainability

## ✨ Notes

- All string operations are case-insensitive where appropriate
- Mark entries are validated to be within 0-100 range
- Names are validated to contain only alphabetic characters (and spaces)
- All averages are rounded to 2 decimal places for consistency
- The code uses both traditional loop indexing and enumeration methods

---

**Author**: Sakshi  
**Date**: April 2026  
**Subject**: Python Basics and Control Flow Assignment
